import pytest
from datetime import datetime

@pytest.fixture
def sample_job_linkedin():
    """Sample LinkedIn job"""
    return {
        "title": "Senior Machine Learning Engineer",
        "company_name": "Google",
        "location": "San Francisco, CA",
        "job_type": "Full-Time",
        "work_mode": "Remote",
        "description": "We are looking for experienced ML engineers to build next-gen AI products.",
        "required_skills": "Python, TensorFlow, PyTorch, Kubernetes",
        "experience_required": "5+ years",
        "salary_min": "150000",
        "salary_max": "250000",
        "currency": "USD",
        "applicant_count": 250,
        "posted_at": datetime.utcnow(),
        "apply_link": "https://linkedin.com/jobs/123",
        "platform": "LinkedIn"
    }

@pytest.fixture
def sample_job_internshala():
    """Sample Internshala internship"""
    return {
        "title": "Machine Learning Internship",
        "company_name": "AI Startup",
        "location": "Bangalore, India",
        "job_type": "Internship",
        "work_mode": "Remote",
        "description": "Join our AI team and build ML models from scratch.",
        "required_skills": "Python, Machine Learning, Data Analysis",
        "experience_required": "Fresher",
        "salary_min": "10000",
        "salary_max": "30000",
        "currency": "INR",
        "applicant_count": 500,
        "posted_at": datetime.utcnow(),
        "apply_link": "https://internshala.com/internship/123",
        "platform": "Internshala"
    }

@pytest.fixture
def sample_job_data_scientist():
    """Sample Data Scientist job"""
    return {
        "title": "Data Scientist",
        "company_name": "Analytics Corp",
        "location": "New York, NY",
        "job_type": "Full-Time",
        "work_mode": "Hybrid",
        "description": "Build data pipelines and create insights from data.",
        "required_skills": "Python, SQL, Tableau, Statistics",
        "experience_required": "3+ years",
        "salary_min": "100000",
        "salary_max": "150000",
        "currency": "USD",
        "applicant_count": 100,
        "posted_at": datetime.utcnow(),
        "apply_link": "https://example.com/jobs/456",
        "platform": "LinkedIn"
    }

@pytest.fixture
def non_aiml_job():
    """Non AI/ML job for testing filtering"""
    return {
        "title": "Sales Representative",
        "company_name": "Sales Corp",
        "location": "New York, NY",
        "job_type": "Full-Time",
        "work_mode": "Onsite",
        "description": "Sell products to enterprise customers.",
        "required_skills": "Sales, Communication, CRM",
        "experience_required": "2+ years",
        "salary_min": "50000",
        "salary_max": "80000",
        "currency": "USD",
        "applicant_count": 150,
        "posted_at": datetime.utcnow(),
        "apply_link": "https://example.com/jobs/sales",
        "platform": "LinkedIn"
    }
