import pytest
import io
from app import create_app
from app.db import init_db

@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client

def test_health_endpoint(client):
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "healthy"
    assert data["model"] == "qwen/qwen3.8-27b"
    assert "key_pool" in data
    assert data["key_pool"]["total_keys"] == 6
    assert data["key_pool"]["available_keys"] == 6
    # Verify no raw API keys are exposed
    for k in data["key_pool"]["keys"]:
        assert "api_key" not in k
        assert "masked_key" in k
        assert k["masked_key"].startswith("gsk_")
        assert "..." in k["masked_key"]

def test_analysis_upload_validation(client):
    # Missing file
    res1 = client.post("/api/v1/analysis", data={})
    assert res1.status_code == 400

    # Non-pdf file
    data = {"resume": (io.BytesIO(b"hello world"), "resume.txt")}
    res2 = client.post("/api/v1/analysis", data=data, content_type="multipart/form-data")
    assert res2.status_code == 400
    assert "Only PDF files" in res2.get_json()["error"]

    # Empty file
    data_empty = {"resume": (io.BytesIO(b""), "empty.pdf")}
    res3 = client.post("/api/v1/analysis", data=data_empty, content_type="multipart/form-data")
    assert res3.status_code == 400

def test_history_and_not_found(client):
    res = client.get("/api/v1/analysis")
    assert res.status_code == 200
    data = res.get_json()
    assert "items" in data
    assert isinstance(data["items"], list)

    res_nf = client.get("/api/v1/analysis/non_existent_id/status")
    assert res_nf.status_code == 404
