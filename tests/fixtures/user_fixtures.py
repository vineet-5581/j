import pytest

@pytest.fixture
def sample_user():
    """Sample user"""
    return {
        "email": "john.doe@example.com",
        "username": "johndoe",
        "password": "SecurePassword123",
        "full_name": "John Doe"
    }

@pytest.fixture
def sample_user_with_preferences():
    """Sample user with preferences"""
    return {
        "email": "jane.smith@example.com",
        "username": "janesmith",
        "password": "SecurePassword456",
        "full_name": "Jane Smith",
        "min_match_score": 0.75,
        "alert_on_internship": True,
        "alert_on_fulltime": True,
        "preferred_locations": "San Francisco, Bangalore, Remote",
        "preferred_work_modes": "Remote, Hybrid",
        "skills": "Python, TensorFlow, PyTorch, Machine Learning",
        "experience_years": 3
    }

@pytest.fixture
def sample_user_ml_enthusiast():
    """ML enthusiast user"""
    return {
        "email": "ml.fan@example.com",
        "username": "mlfan",
        "password": "MLPassw0rd",
        "full_name": "ML Enthusiast",
        "skills": "Python, Deep Learning, NLP, Computer Vision",
        "experience_years": 5,
        "preferred_locations": "Remote",
        "preferred_work_modes": "Remote",
        "alert_on_internship": False,
        "alert_on_fulltime": True
    }
