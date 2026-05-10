import pytest
from app.scrapers.base_scraper import BaseScraper

class ConcreteScraper(BaseScraper):
    """Concrete implementation for testing"""
    def scrape(self):
        return []
    
    def parse_job(self, job_element):
        return {}

class TestBaseScraper:
    """Test Base Scraper"""
    
    @pytest.fixture
    def scraper(self):
        """Scraper fixture"""
        return ConcreteScraper("Test Platform")
    
    def test_scraper_initialization(self, scraper):
        """Test scraper initializes correctly"""
        assert scraper is not None
        assert scraper.platform_name == "Test Platform"
    
    def test_user_agents_exist(self, scraper):
        """Test user agents list is not empty"""
        assert len(scraper.USER_AGENTS) > 0
    
    def test_get_random_user_agent(self, scraper):
        """Test random user agent selection"""
        agent = scraper.get_random_user_agent()
        assert agent is not None
        assert isinstance(agent, str)
        assert len(agent) > 0
    
    def test_random_user_agents_vary(self, scraper):
        """Test that random user agents can vary"""
        agents = [scraper.get_random_user_agent() for _ in range(10)]
        assert len(set(agents)) > 1  # Should have variety
    
    def test_get_random_delay(self, scraper):
        """Test random delay generation"""
        delay = scraper.get_random_delay(1, 3)
        assert 1 <= delay <= 3
        assert isinstance(delay, float)
    
    def test_get_random_delay_custom_range(self, scraper):
        """Test random delay with custom range"""
        delay = scraper.get_random_delay(5, 10)
        assert 5 <= delay <= 10
    
    def test_scrape_method_abstract(self):
        """Test scrape method is abstract"""
        with pytest.raises(TypeError):
            BaseScraper("Platform")
