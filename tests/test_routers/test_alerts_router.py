import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

class TestAlertsRouter:
    """Test Alerts API Router"""
    
    def test_list_alerts_endpoint(self):
        """Test GET /api/v1/alerts/"""
        response = client.get("/api/v1/alerts/")
        assert response.status_code in [200, 401]  # Might need auth
    
    def test_list_alerts_with_pagination(self):
        """Test list alerts with pagination"""
        response = client.get("/api/v1/alerts/?skip=0&limit=10")
        assert response.status_code in [200, 401]
    
    def test_get_alert_stats(self):
        """Test GET /api/v1/alerts/summary/stats"""
        response = client.get("/api/v1/alerts/summary/stats")
        assert response.status_code in [200, 404]
    
    def test_get_alert_detail(self):
        """Test GET /api/v1/alerts/{alert_id}"""
        response = client.get("/api/v1/alerts/1")
        assert response.status_code in [200, 404]
    
    def test_mark_alert_read(self):
        """Test POST /api/v1/alerts/{alert_id}/mark-read"""
        response = client.post("/api/v1/alerts/1/mark-read")
        assert response.status_code in [200, 404]
