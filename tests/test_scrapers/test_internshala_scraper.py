import pytest
from app.scrapers.internshala_scraper import InternScraper

@pytest.fixture
def internshala_scraper():
    """Internshala scraper fixture"""
    return InternScraper()

class TestInternScraper:
    """Test Internshala Scraper"""
    
    def test_scraper_initialization(self, internshala_scraper):
        """Test scraper initializes correctly"""
        assert internshala_scraper is not None
        assert internshala_scraper.platform_name == "Internshala"
    
    def test_scrape_returns_list(self, internshala_scraper):
        """Test scrape returns list"""
        result = internshala_scraper.scrape()
        assert isinstance(result, list)
    
    def test_scrape_with_keywords(self, internshala_scraper):
        """Test scrape with search keywords"""
        result = internshala_scraper.scrape(search_keywords="ML Internship")
        assert isinstance(result, list)
    
    def test_parse_job_returns_dict(self, internshala_scraper):
        """Test parse_job returns dictionary"""
        job_element = None  # Placeholder
        result = internshala_scraper.parse_job(job_element)
        assert isinstance(result, dict)
    
    def test_parse_job_job_type_internship(self, internshala_scraper):
        """Test parse_job sets job_type as Internship"""
        job_element = None
        result = internshala_scraper.parse_job(job_element)
        assert result.get("job_type") == "Internship"
    
    def test_parse_job_has_stipend(self, internshala_scraper):
        """Test parse_job includes stipend info"""
        job_element = None
        result = internshala_scraper.parse_job(job_element)
        assert "salary_min" in result  # Stipend stored as salary_min
