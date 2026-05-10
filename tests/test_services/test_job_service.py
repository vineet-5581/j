import pytest
from app.services.job_service import JobService

@pytest.fixture
def job_service():
    """Job service fixture"""
    return JobService()

class TestJobService:
    """Test Job Service"""
    
    def test_service_initialization(self, job_service):
        """Test service initializes correctly"""
        assert job_service is not None
    
    def test_create_job(self, job_service):
        """Test create job"""
        job_data = {
            "title": "ML Engineer",
            "company_name": "Tech Corp",
            "location": "Remote"
        }
        result = job_service.create_job(job_data)
        assert result is not None
        assert result["title"] == "ML Engineer"
    
    def test_get_jobs(self, job_service):
        """Test get jobs with pagination"""
        result = job_service.get_jobs(skip=0, limit=10)
        assert isinstance(result, list)
    
    def test_get_trending_jobs(self, job_service):
        """Test get trending jobs"""
        result = job_service.get_trending_jobs(limit=10)
        assert isinstance(result, list)
    
    def test_search_jobs(self, job_service):
        """Test search jobs by keyword"""
        result = job_service.search_jobs("Machine Learning")
        assert isinstance(result, list)
    
    def test_filter_by_category(self, job_service):
        """Test filter jobs by category"""
        result = job_service.filter_by_category("ML Engineer")
        assert isinstance(result, list)
