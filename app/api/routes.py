import uuid
import threading
from flask import Blueprint, request, jsonify
from werkzeug.utils import secure_filename

from ..config import Config
from ..db import save_analysis_record, get_analysis_by_id, list_analyses, delete_analysis, clear_all_analyses
from ..analysis.pipeline import AnalysisPipeline
from ..llm.groq_service import groq_service

api_bp = Blueprint("api", __name__, url_prefix="/api/v1")
pipeline = AnalysisPipeline()

def _run_pipeline_background(analysis_id: str, filename: str, pdf_bytes: bytes, job_description: str):
    try:
        pipeline.run(analysis_id, filename, pdf_bytes, job_description)
    except Exception:
        # Errors are caught and persisted into database by pipeline.run
        pass

@api_bp.route("/analysis", methods=["POST"])
def create_analysis():
    if "resume" not in request.files:
        return jsonify({"error": "No resume file provided in the request"}), 400

    file = request.files["resume"]
    if file.filename == "":
        return jsonify({"error": "No file selected"}), 400

    filename = secure_filename(file.filename)
    if not filename.lower().endswith(".pdf"):
        return jsonify({"error": "Only PDF files (.pdf) are supported"}), 400

    pdf_bytes = file.read()
    if len(pdf_bytes) == 0:
        return jsonify({"error": "The uploaded PDF file is empty"}), 400

    if len(pdf_bytes) > Config.MAX_CONTENT_LENGTH:
        return jsonify({"error": f"File size exceeds the {Config.MAX_FILE_SIZE_MB}MB limit"}), 400

    job_description = request.form.get("job_description", "").strip()

    analysis_id = f"analysis_{uuid.uuid4().hex[:12]}"
    save_analysis_record(analysis_id=analysis_id, filename=filename, status="processing")

    # Launch pipeline in background thread for instant responsive feedback
    thread = threading.Thread(
        target=_run_pipeline_background,
        args=(analysis_id, filename, pdf_bytes, job_description),
        daemon=True
    )
    thread.start()

    return jsonify({
        "analysis_id": analysis_id,
        "status": "processing",
        "filename": filename
    }), 202

@api_bp.route("/analysis/<analysis_id>/status", methods=["GET"])
def get_analysis_status(analysis_id: str):
    record = get_analysis_by_id(analysis_id)
    if not record:
        return jsonify({"error": "Analysis not found"}), 404

    return jsonify({
        "analysis_id": record["id"],
        "status": record["status"],
        "ats_score": record["ats_score"],
        "job_match_score": record["job_match_score"],
        "security_risk": record["security_risk"],
        "error_message": record["error_message"]
    })

@api_bp.route("/analysis/<analysis_id>", methods=["GET"])
@api_bp.route("/analysis/<analysis_id>/results", methods=["GET"])
def get_analysis_results(analysis_id: str):
    record = get_analysis_by_id(analysis_id)
    if not record:
        return jsonify({"error": "Analysis not found"}), 404

    if record["status"] == "failed":
        return jsonify({
            "analysis_id": record["id"],
            "status": "failed",
            "error_message": record.get("error_message") or "Analysis failed. Please try again."
        }), 422

    if record["status"] == "processing":
        return jsonify({
            "analysis_id": record["id"],
            "status": "processing",
            "message": "Analysis in progress"
        }), 202

    results = record.get("results")
    if not results:
        return jsonify({"error": "Results not available"}), 500

    return jsonify(results), 200

@api_bp.route("/analysis", methods=["GET"])
def get_analysis_history():
    limit = request.args.get("limit", default=50, type=int)
    offset = request.args.get("offset", default=0, type=int)
    items = list_analyses(limit=limit, offset=offset)
    return jsonify({
        "count": len(items),
        "items": items
    })

@api_bp.route("/analysis/<analysis_id>", methods=["DELETE"])
@api_bp.route("/analysis/<analysis_id>/delete", methods=["POST", "DELETE"])
def remove_analysis(analysis_id: str):
    success = delete_analysis(analysis_id)
    if not success:
        return jsonify({"error": "Analysis not found"}), 404
    return jsonify({"message": "Analysis deleted successfully", "id": analysis_id}), 200

@api_bp.route("/analysis/clear-all", methods=["POST"])
def clear_all():
    deleted_count = clear_all_analyses()
    return jsonify({"message": "All history cleared", "deleted_count": deleted_count}), 200

@api_bp.route("/health", methods=["GET"])
def health_check():
    pool_status = groq_service.key_pool.get_pool_status()
    available_keys = sum(1 for k in pool_status if k["status"] == "AVAILABLE")
    return jsonify({
        "status": "healthy",
        "service": "SafeResume Intelligence Core",
        "key_pool": {
            "total_keys": len(pool_status),
            "available_keys": available_keys,
            "keys": pool_status
        }
    })
