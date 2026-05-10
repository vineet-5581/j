import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from app.main import app
from app.database import Base, get_db

# SQLite database for testing
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)

def override_get_db():
    """Override database dependency for testing"""
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

@pytest.fixture(scope="function")
def db():
    """Database session fixture"""
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    yield db
    db.close()
    Base.metadata.drop_all(bind=engine)

@pytest.fixture(scope="function")
def client():
    """FastAPI test client"""
    return TestClient(app)

@pytest.fixture
def sample_job_data():
    """Sample job data for testing"""
    return {
        "title": "Machine Learning Engineer",
        "company_name": "Tech Corp",
        "location": "San Francisco, CA",
        "job_type": "Full-Time",
        "work_mode": "Remote",
        "description": "We are looking for an ML engineer to build ML models.",
        "required_skills": "Python, TensorFlow, PyTorch",
        "salary_min": "120000",
        "salary_max": "180000",
        "applicant_count": 15,
        "apply_link": "https://example.com/apply",
        "platform": "LinkedIn"
    }

@pytest.fixture
def sample_user_data():
    """Sample user data for testing"""
    return {
        "email": "test@example.com",
        "username": "testuser",
        "password": "TestPassword123",
        "full_name": "Test User"
    }
