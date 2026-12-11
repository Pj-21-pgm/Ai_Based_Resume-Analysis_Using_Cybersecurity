import sqlite3
import json
from typing import Optional, Dict, Any, List
from .config import Config

def get_db_connection():
    conn = sqlite3.connect(Config.DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS analyses (
        id TEXT PRIMARY KEY,
        filename TEXT NOT NULL,
        status TEXT NOT NULL,
        ats_score INTEGER,
        job_match_score INTEGER,
        security_risk TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        completed_at TIMESTAMP,
        model TEXT,
        prompt_version TEXT,
        error_message TEXT,
        result_json TEXT
    );
    """)
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS security_findings (
        id TEXT PRIMARY KEY,
        analysis_id TEXT NOT NULL,
        type TEXT NOT NULL,
        severity TEXT NOT NULL,
        title TEXT NOT NULL,
        description TEXT NOT NULL,
        location TEXT,
        evidence TEXT,
        recommendation TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (analysis_id) REFERENCES analyses (id) ON DELETE CASCADE
    );
    """)
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS recommendations (
        id TEXT PRIMARY KEY,
        analysis_id TEXT NOT NULL,
        category TEXT NOT NULL,
        title TEXT NOT NULL,
        description TEXT NOT NULL,
        priority TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (analysis_id) REFERENCES analyses (id) ON DELETE CASCADE
    );
    """)
    
    cursor.execute("""
    CREATE INDEX IF NOT EXISTS idx_analyses_created_at ON analyses (created_at DESC);
    """)
    cursor.execute("""
    CREATE INDEX IF NOT EXISTS idx_findings_analysis_id ON security_findings (analysis_id);
    """)
    
    conn.commit()
    conn.close()

def save_analysis_record(
    analysis_id: str,
    filename: str,
    status: str = "processing",
    model: str = Config.GROQ_MODEL,
    prompt_version: str = Config.PROMPT_VERSION
):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO analyses (id, filename, status, model, prompt_version)
        VALUES (?, ?, ?, ?, ?)
    """, (analysis_id, filename, status, model, prompt_version))
    conn.commit()
    conn.close()

def update_analysis_result(
    analysis_id: str,
    status: str,
    ats_score: Optional[int],
    job_match_score: Optional[int],
    security_risk: Optional[str],
    result_data: Dict[str, Any],
    error_message: Optional[str] = None
):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE analyses
        SET status = ?,
            ats_score = ?,
            job_match_score = ?,
            security_risk = ?,
            result_json = ?,
            error_message = ?,
            completed_at = CURRENT_TIMESTAMP
        WHERE id = ?
    """, (
        status,
        ats_score,
        job_match_score,
        security_risk,
        json.dumps(result_data) if result_data else None,
        error_message,
        analysis_id
    ))
    
    if result_data and "security" in result_data:
        cursor.execute("DELETE FROM security_findings WHERE analysis_id = ?", (analysis_id,))
        findings = result_data["security"].get("findings", [])
        for idx, f in enumerate(findings):
            cursor.execute("""
                INSERT OR REPLACE INTO security_findings (id, analysis_id, type, severity, title, description, location, evidence, recommendation)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                f.get("id", f"{analysis_id}_f_{idx}_{hash(f.get('title', ''))}"),
                analysis_id,
                f.get("type", "security"),
                f.get("severity", "LOW"),
                f.get("title", ""),
                f.get("description", ""),
                f.get("location", ""),
                f.get("evidence", ""),
                f.get("recommendation", "")
            ))
            
    if result_data and "recommendations" in result_data:
        cursor.execute("DELETE FROM recommendations WHERE analysis_id = ?", (analysis_id,))
        recs = result_data.get("recommendations", [])
        for idx, r in enumerate(recs):
            cursor.execute("""
                INSERT OR REPLACE INTO recommendations (id, analysis_id, category, title, description, priority)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                r.get("id", f"{analysis_id}_r_{idx}_{hash(r.get('title', ''))}"),
                analysis_id,
                r.get("category", "General"),
                r.get("title", ""),
                r.get("description", ""),
                r.get("priority", "MEDIUM")
            ))
            
    conn.commit()
    conn.close()

def get_analysis_by_id(analysis_id: str) -> Optional[Dict[str, Any]]:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM analyses WHERE id = ?", (analysis_id,))
    row = cursor.fetchone()
    conn.close()
    if not row:
        return None
    res = dict(row)
    if res.get("result_json"):
        try:
            res["results"] = json.loads(res["result_json"])
        except Exception:
            res["results"] = None
    return res

def list_analyses(limit: int = 50, offset: int = 0) -> List[Dict[str, Any]]:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, filename, status, ats_score, job_match_score, security_risk, created_at, completed_at, error_message
        FROM analyses
        ORDER BY created_at DESC
        LIMIT ? OFFSET ?
    """, (limit, offset))
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]

def delete_analysis(analysis_id: str) -> bool:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM security_findings WHERE analysis_id = ?", (analysis_id,))
    cursor.execute("DELETE FROM recommendations WHERE analysis_id = ?", (analysis_id,))
    cursor.execute("DELETE FROM analyses WHERE id = ?", (analysis_id,))
    affected = cursor.rowcount
    conn.commit()
    conn.close()
    return affected > 0

def clear_all_analyses() -> int:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM security_findings")
    cursor.execute("DELETE FROM recommendations")
    cursor.execute("DELETE FROM analyses")
    count = cursor.rowcount
    conn.commit()
    conn.close()
    return count
