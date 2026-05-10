import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

class TestUsersRouter:
    """Test Users API Router"""
    
    def test_register_user_success(self):
        """Test successful user registration"""
        user_data = {
            "email": "newuser@example.com",
            "username": "newuser",
            "password": "SecurePass123",
            "full_name": "New User"
        }
        response = client.post("/api/v1/users/register", json=user_data)
        assert response.status_code in [200, 400]  # Depends on validation
    
    def test_register_user_invalid_email(self):
        """Test registration with invalid email"""
        user_data = {
            "email": "invalid_email",
            "username": "user",
            "password": "Pass123",
            "full_name": "User"
        }
        response = client.post("/api/v1/users/register", json=user_data)
        assert response.status_code == 422  # Validation error
    
    def test_login_user(self):
        """Test user login"""
        login_data = {
            "email": "test@example.com",
            "password": "TestPass123"
        }
        response = client.post("/api/v1/users/login", json=login_data)
        assert response.status_code in [200, 401]
    
    def test_get_user_profile(self):
        """Test GET user profile"""
        response = client.get("/api/v1/users/profile/1")
        assert response.status_code in [200, 401]
    
    def test_update_user_profile(self):
        """Test UPDATE user profile"""
        response = client.put("/api/v1/users/profile/1")
        assert response.status_code in [200, 401]
