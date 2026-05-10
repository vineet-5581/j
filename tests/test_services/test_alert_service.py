import pytest
from app.services.alert_service import AlertService

@pytest.fixture
def alert_service():
    """Alert service fixture"""
    return AlertService()

class TestAlertService:
    """Test Alert Service"""
    
    def test_service_initialization(self, alert_service):
        """Test service initializes correctly"""
        assert alert_service is not None
    
    def test_create_alert(self, alert_service):
        """Test create alert"""
        result = alert_service.create_alert(user_id=1, job_id=1)
        assert result is not None
        assert result["user_id"] == 1
        assert result["job_id"] == 1
    
    def test_send_alert(self, alert_service):
        """Test send alert"""
        result = alert_service.send_alert(alert_id=1)
        assert isinstance(result, bool)
    
    def test_get_alerts(self, alert_service):
        """Test get user alerts"""
        result = alert_service.get_alerts(user_id=1)
        assert isinstance(result, list)
    
    def test_mark_alert_read(self, alert_service):
        """Test mark alert as read"""
        result = alert_service.mark_alert_read(alert_id=1)
        assert isinstance(result, bool)
