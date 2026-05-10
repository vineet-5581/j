import pytest
from datetime import datetime
from app.agents.notification_agent import NotificationAgent

@pytest.fixture
def notification_agent():
    """Notification agent fixture"""
    return NotificationAgent(
        smtp_server="smtp.gmail.com",
        smtp_port=587,
        username="test@gmail.com",
        password="testpass"
    )

class TestNotificationAgent:
    """Test Notification Agent"""
    
    def test_agent_initialization(self, notification_agent):
        """Test agent initializes correctly"""
        assert notification_agent is not None
        assert notification_agent.smtp_server == "smtp.gmail.com"
        assert notification_agent.smtp_port == 587
    
    def test_create_html_email(self, notification_agent):
        """Test HTML email creation"""
        job_data = {
            "title": "ML Engineer",
            "company_name": "Tech Corp",
            "location": "Remote",
            "job_type": "Full-Time",
            "work_mode": "Remote",
            "description": "Build ML models",
            "required_skills": "Python, TensorFlow",
            "salary_min": "100000",
            "applicant_count": 10,
            "posted_at": "2024-01-10",
            "apply_link": "https://example.com"
        }
        
        scores = {
            "freshness_score": 0.9,
            "relevance_score": 0.95,
            "competition_score": 0.8,
            "priority_score": 0.88,
            "urgency_level": "high"
        }
        
        html = notification_agent.create_html_email(job_data, scores)
        
        assert "<html>" in html
        assert "ML Engineer" in html
        assert "Tech Corp" in html
        assert "Remote" in html
    
    def test_html_email_contains_scores(self, notification_agent):
        """Test HTML email contains score information"""
        job_data = {
            "title": "ML Engineer",
            "company_name": "Tech Corp",
            "location": "Remote",
            "job_type": "Full-Time",
            "work_mode": "Remote",
            "description": "Build ML models",
            "required_skills": "Python",
            "salary_min": "100000",
            "applicant_count": 10,
            "posted_at": "2024-01-10",
            "apply_link": "https://example.com"
        }
        
        scores = {
            "freshness_score": 0.9,
            "relevance_score": 0.95,
            "competition_score": 0.8,
            "priority_score": 0.88,
            "urgency_level": "high"
        }
        
        html = notification_agent.create_html_email(job_data, scores)
        
        assert "Match Scores" in html
        assert "Freshness" in html
        assert "Relevance" in html
    
    def test_html_email_apply_button(self, notification_agent):
        """Test HTML email contains apply button"""
        job_data = {
            "title": "ML Engineer",
            "company_name": "Tech Corp",
            "location": "Remote",
            "job_type": "Full-Time",
            "work_mode": "Remote",
            "description": "Build ML models",
            "required_skills": "Python",
            "salary_min": "100000",
            "applicant_count": 10,
            "posted_at": "2024-01-10",
            "apply_link": "https://example.com/apply"
        }
        
        scores = {
            "freshness_score": 0.9,
            "relevance_score": 0.95,
            "competition_score": 0.8,
            "priority_score": 0.88,
            "urgency_level": "high"
        }
        
        html = notification_agent.create_html_email(job_data, scores)
        
        assert "Apply Now" in html
        assert "https://example.com/apply" in html
