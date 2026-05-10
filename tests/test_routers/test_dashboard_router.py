import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

class TestDashboardRouter:
    """Test Dashboard API Router"""
    
    def test_get_dashboard_stats(self):
        """Test GET /api/v1/dashboard/stats"""
        response = client.get("/api/v1/dashboard/stats")
        assert response.status_code in [200, 401]
    
    def test_stats_response_structure(self):
        """Test stats response has required fields"""
        response = client.get("/api/v1/dashboard/stats")
        if response.status_code == 200:
            data = response.json()
            required_fields = ["total_jobs", "total_alerts_sent", "total_users"]
            for field in required_fields:
                assert field in data
    
    def test_get_jobs_by_platform(self):
        """Test GET /api/v1/dashboard/jobs/by-platform"""
        response = client.get("/api/v1/dashboard/jobs/by-platform")
        assert response.status_code in [200, 401]
    
    def test_get_scraper_status(self):
        """Test GET /api/v1/dashboard/scraper-status"""
        response = client.get("/api/v1/dashboard/scraper-status")
        assert response.status_code in [200, 401]
    
    def test_get_trending_companies(self):
        """Test GET /api/v1/dashboard/trending-companies"""
        response = client.get("/api/v1/dashboard/trending-companies")
        assert response.status_code in [200, 401]
    
    def test_get_top_locations(self):
        """Test GET /api/v1/dashboard/top-locations"""
        response = client.get("/api/v1/dashboard/top-locations")
        assert response.status_code in [200, 401]
