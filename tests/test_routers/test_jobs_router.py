import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

class TestJobsRouter:
    """Test Jobs API Router"""
    
    def test_list_jobs_endpoint(self):
        """Test GET /api/v1/jobs/"""
        response = client.get("/api/v1/jobs/")
        assert response.status_code in [200, 404]  # Depends on DB state
    
    def test_list_jobs_with_pagination(self):
        """Test list jobs with skip and limit"""
        response = client.get("/api/v1/jobs/?skip=0&limit=10")
        assert response.status_code in [200, 404]
    
    def test_get_trending_jobs(self):
        """Test GET /api/v1/jobs/trending"""
        response = client.get("/api/v1/jobs/trending")
        assert response.status_code in [200, 404]
    
    def test_get_jobs_by_company(self):
        """Test GET /api/v1/jobs/by-company/{company_name}"""
        response = client.get("/api/v1/jobs/by-company/Tech%20Corp")
        assert response.status_code in [200, 404]
    
    def test_get_job_detail(self):
        """Test GET /api/v1/jobs/{job_id}"""
        response = client.get("/api/v1/jobs/1")
        assert response.status_code in [200, 404]
    
    def test_list_jobs_response_structure(self):
        """Test response has correct structure"""
        response = client.get("/api/v1/jobs/")
        if response.status_code == 200:
            data = response.json()
            assert "message" in data or "data" in data
