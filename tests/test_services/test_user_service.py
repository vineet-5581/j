import pytest
from app.services.user_service import UserService

@pytest.fixture
def user_service():
    """User service fixture"""
    return UserService()

class TestUserService:
    """Test User Service"""
    
    def test_service_initialization(self, user_service):
        """Test service initializes correctly"""
        assert user_service is not None
    
    def test_register_user(self, user_service):
        """Test user registration"""
        result = user_service.register_user(
            email="test@example.com",
            username="testuser",
            password="SecurePass123"
        )
        assert result is not None
        assert result["email"] == "test@example.com"
    
    def test_authenticate_user(self, user_service):
        """Test user authentication"""
        result = user_service.authenticate_user(
            email="test@example.com",
            password="SecurePass123"
        )
        # Returns None if not found or None on failure
    
    def test_get_user_preferences(self, user_service):
        """Test get user preferences"""
        result = user_service.get_user_preferences(user_id=1)
        assert isinstance(result, dict)
    
    def test_update_user_preferences(self, user_service):
        """Test update user preferences"""
        preferences = {"prefer_remote": True, "prefer_internship": False}
        result = user_service.update_user_preferences(user_id=1, preferences=preferences)
        assert isinstance(result, bool)
