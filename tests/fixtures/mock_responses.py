import pytest
from unittest.mock import Mock

@pytest.fixture
def mock_scraper_response():
    """Mock scraper API response"""
    return [
        {
            "title": "ML Engineer",
            "company_name": "Tech Co",
            "location": "Remote",
            "posted_at": "2024-01-10",
            "url": "https://example.com/job/1"
        },
        {
            "title": "Data Scientist",
            "company_name": "Analytics Inc",
            "location": "New York",
            "posted_at": "2024-01-10",
            "url": "https://example.com/job/2"
        }
    ]

@pytest.fixture
def mock_email_response():
    """Mock email sending response"""
    return {
        "status": "success",
        "message_id": "msg_123456",
        "recipient": "user@example.com",
        "sent_at": "2024-01-10T10:30:00Z"
    }

@pytest.fixture
def mock_classification_response():
    """Mock classification API response"""
    return {
        "is_aiml_relevant": True,
        "category": "ML Engineer",
        "confidence": 0.95,
        "content_hash": "abc123def456"
    }
