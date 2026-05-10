import pytest
from app.scrapers.linkedin_scraper import LinkedInScraper

@pytest.fixture
def linkedin_scraper():
    """LinkedIn scraper fixture"""
    return LinkedInScraper()

class TestLinkedInScraper:
    """Test LinkedIn Scraper"""
    
    def test_scraper_initialization(self, linkedin_scraper):
        """Test scraper initializes correctly"""
        assert linkedin_scraper is not None
        assert linkedin_scraper.platform_name == "LinkedIn"
    
    def test_scrape_returns_list(self, linkedin_scraper):
        """Test scrape returns list"""
        result = linkedin_scraper.scrape()
        assert isinstance(result, list)
    
    def test_scrape_with_keywords(self, linkedin_scraper):
        """Test scrape with search keywords"""
        result = linkedin_scraper.scrape(search_keywords="Data Science")
        assert isinstance(result, list)
    
    def test_parse_job_returns_dict(self, linkedin_scraper):
        """Test parse_job returns dictionary"""
        job_element = None  # Placeholder
        result = linkedin_scraper.parse_job(job_element)
        assert isinstance(result, dict)
    
    def test_parse_job_has_required_fields(self, linkedin_scraper):
        """Test parse_job includes required fields"""
        job_element = None
        result = linkedin_scraper.parse_job(job_element)
        
        required_fields = [
            "title", "company_name", "location", "job_type",
            "description", "apply_link", "platform"
        ]
        
        for field in required_fields:
            assert field in result
