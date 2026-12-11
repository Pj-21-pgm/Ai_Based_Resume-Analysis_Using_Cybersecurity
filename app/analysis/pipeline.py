import time
import logging
from typing import Dict, Any, Optional
from concurrent.futures import ThreadPoolExecutor

from ..resume.pdf_extractor import PDFExtractor, PDFExtractionError
from ..resume.structure_parser import StructureParser
from ..security.pii_detector import PIIDetector
from ..security.url_scanner import URLScanner
from ..security.document_checker import DocumentChecker
from ..security.risk_engine import RiskEngine
from ..llm.groq_service import groq_service, LLMServiceUnavailableError
from ..matching.matcher import MatchingEngine
from ..analysis.ats_analyzer import ATSAnalyzer
from ..analysis.recommendation_engine import RecommendationEngine
from ..db import update_analysis_result

logger = logging.getLogger(__name__)

class AnalysisPipeline:
    def __init__(self):
        self.pdf_extractor = PDFExtractor()
        self.structure_parser = StructureParser()
        self.pii_detector = PIIDetector()
        self.url_scanner = URLScanner()
        self.doc_checker = DocumentChecker()
        self.risk_engine = RiskEngine()
        self.matching_engine = MatchingEngine()
        self.ats_analyzer = ATSAnalyzer()
        self.recommendation_engine = RecommendationEngine()

    def run(
        self,
        analysis_id: str,
        filename: str,
        pdf_bytes: bytes,
        job_description: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Executes the end-to-end SafeResume processing pipeline:
        PDF extraction -> Security/Privacy analysis -> LLM structure extraction -> Job matching -> ATS scoring -> Recommendations.
        """
        start_time = time.time()
        
        try:
            # 1. PDF Extraction
            raw_text, pdf_links, fitz_doc, pdf_meta = self.pdf_extractor.extract_from_bytes(pdf_bytes)
            sections = self.structure_parser.parse_sections(raw_text)

            # 2. Parallel Deterministic Security & Privacy Scanning
            # Independent operations run safely in parallel as recommended in SYSTEM_DESIGN #70
            with ThreadPoolExecutor(max_workers=3) as executor:
                pii_future = executor.submit(self.pii_detector.scan, raw_text)
                url_future = executor.submit(self.url_scanner.scan, raw_text, pdf_links)
                doc_future = executor.submit(self.doc_checker.check_pdf_document, fitz_doc, raw_text)

                pii_findings = pii_future.result()
                url_findings, url_inventory = url_future.result()
                doc_findings, doc_info = doc_future.result()

            # Merge all security findings and compute deterministic risk
            all_findings = pii_findings + url_findings + doc_findings
            # Ensure unique IDs for findings
            for idx, f in enumerate(all_findings):
                f["id"] = f"{analysis_id}_f_{idx+1}"

            security_eval = self.risk_engine.evaluate(all_findings)
            overall_risk = security_eval["overall_risk"]

            # 3. LLM Structured Resume Extraction (with prompt injection boundaries & round-robin key pool)
            try:
                llm_resume_data = groq_service.extract_resume_data(raw_text)
            except LLMServiceUnavailableError as e:
                logger.warning(f"LLM extraction unavailable: {e}. Falling back to deterministic parsed sections.")
                llm_resume_data = {
                    "name": filename.replace(".pdf", "").replace("_", " ").title(),
                    "email": "",
                    "phone": "",
                    "location": "",
                    "summary": sections.get("summary", ""),
                    "skills": [{"category": "Extracted Skills", "items": list(self.matching_engine.extract_keywords_and_skills(raw_text))}],
                    "experience": [],
                    "education": [],
                    "projects": [],
                    "certifications": []
                }

            # Flatten skills for matching & overview (handling both dict categories and flat lists)
            all_skills_flat = []
            raw_skills = llm_resume_data.get("skills", [])
            if isinstance(raw_skills, list):
                for group in raw_skills:
                    if isinstance(group, dict):
                        items = group.get("items", [])
                        if isinstance(items, list):
                            all_skills_flat.extend([str(it) for it in items if it])
                        elif isinstance(items, str):
                            all_skills_flat.append(items)
                    elif isinstance(group, str):
                        all_skills_flat.append(group)
            elif isinstance(raw_skills, str):
                all_skills_flat.extend([s.strip() for s in raw_skills.split(",") if s.strip()])

            # 4. Job Matching (if job description provided)
            job_match_data = None
            job_match_score = None
            if job_description and job_description.strip():
                try:
                    summary_context = f"Skills: {', '.join(all_skills_flat)}\nSummary: {llm_resume_data.get('summary', '')}"
                    llm_match_raw = groq_service.match_job_description(summary_context, job_description)
                except Exception as e:
                    logger.warning(f"LLM job match skipped/fallback: {e}")
                    llm_match_raw = None

                job_match_data = self.matching_engine.match(
                    resume_text=raw_text,
                    resume_skills_list=all_skills_flat,
                    job_description=job_description,
                    llm_match_data=llm_match_raw
                )
                job_match_score = job_match_data["score"]

            # 5. ATS Analysis
            ats_data = self.ats_analyzer.analyze(
                raw_text=raw_text,
                sections=sections,
                extracted_data=llm_resume_data,
                pdf_metadata=pdf_meta,
                links=pdf_links
            )
            ats_score = ats_data["score"]

            # 6. Actionable Recommendations
            recommendations = self.recommendation_engine.generate(
                security_findings=all_findings,
                ats_data=ats_data,
                job_match_data=job_match_data,
                extracted_data=llm_resume_data
            )

            duration = round(time.time() - start_time, 2)

            # Final structured result according to SYSTEM_DESIGN #49
            final_result = {
                "analysis_id": analysis_id,
                "filename": filename,
                "duration_seconds": duration,
                "resume": {
                    "name": llm_resume_data.get("name", "Candidate"),
                    "email": llm_resume_data.get("email", ""),
                    "phone": llm_resume_data.get("phone", ""),
                    "location": llm_resume_data.get("location", ""),
                    "summary": llm_resume_data.get("summary", ""),
                    "skills": llm_resume_data.get("skills", []),
                    "skills_count": len(all_skills_flat),
                    "experience": llm_resume_data.get("experience", []),
                    "experience_count": len(llm_resume_data.get("experience", [])),
                    "education": llm_resume_data.get("education", []),
                    "education_count": len(llm_resume_data.get("education", [])),
                    "projects": llm_resume_data.get("projects", []),
                    "projects_count": len(llm_resume_data.get("projects", [])),
                    "certifications": llm_resume_data.get("certifications", [])
                },
                "ats": ats_data,
                "job_match": job_match_data,
                "security": {
                    "risk": overall_risk.lower(),
                    "summary_message": security_eval["summary_message"],
                    "counts": security_eval["counts"],
                    "subcategories": security_eval["subcategories"],
                    "findings": all_findings,
                    "url_inventory": url_inventory,
                    "document_info": doc_info
                },
                "recommendations": recommendations
            }

            # Update SQLite database
            update_analysis_result(
                analysis_id=analysis_id,
                status="completed",
                ats_score=ats_score,
                job_match_score=job_match_score,
                security_risk=overall_risk,
                result_data=final_result
            )

            return final_result

        except PDFExtractionError as e:
            err_msg = str(e)
            logger.error(f"PDF extraction error for {analysis_id}: {err_msg}")
            update_analysis_result(
                analysis_id=analysis_id,
                status="failed",
                ats_score=None,
                job_match_score=None,
                security_risk=None,
                result_data={},
                error_message=err_msg
            )
            raise

        except Exception as e:
            err_msg = f"Analysis pipeline failed: {str(e)}"
            logger.exception(f"Unexpected error in pipeline for {analysis_id}: {e}")
            update_analysis_result(
                analysis_id=analysis_id,
                status="failed",
                ats_score=None,
                job_match_score=None,
                security_risk=None,
                result_data={},
                error_message="We couldn't complete the resume analysis. Please ensure the file is a valid PDF and try again."
            )
            raise
