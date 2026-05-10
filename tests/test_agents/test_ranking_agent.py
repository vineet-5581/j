import pytest
from datetime import datetime, timedelta
from app.agents.ranking_agent import RankingAgent

@pytest.fixture
def ranking_agent():
    """Ranking agent fixture"""
    return RankingAgent()

class TestRankingAgent:
    """Test Ranking Agent"""
    
    def test_agent_initialization(self, ranking_agent):
        """Test agent initializes correctly"""
        assert ranking_agent is not None
        assert ranking_agent.WEIGHTS is not None
        assert sum(ranking_agent.WEIGHTS.values()) == 1.0
    
    def test_freshness_score_new_job(self, ranking_agent):
        """Test freshness score for newly posted job"""
        now = datetime.utcnow()
        score = ranking_agent.calculate_freshness_score(now)
        assert score > 0.9  # Very fresh job should have high score
    
    def test_freshness_score_old_job(self, ranking_agent):
        """Test freshness score for old job"""
        old_date = datetime.utcnow() - timedelta(days=7)
        score = ranking_agent.calculate_freshness_score(old_date)
        assert 0 <= score < 0.5  # Old job should have lower score
    
    def test_competition_score_no_applicants(self, ranking_agent):
        """Test competition score with no applicants"""
        score = ranking_agent.calculate_competition_score(0)
        assert score == 1.0  # Perfect score for no competition
    
    def test_competition_score_many_applicants(self, ranking_agent):
        """Test competition score with many applicants"""
        score = ranking_agent.calculate_competition_score(1000)
        assert 0 <= score < 0.3  # Low score for high competition
    
    def test_competition_score_unknown(self, ranking_agent):
        """Test competition score with unknown applicant count"""
        score = ranking_agent.calculate_competition_score(None)
        assert score == 0.5  # Neutral score for unknown
    
    def test_match_score_exact_match(self, ranking_agent):
        """Test match score with exact skill match"""
        score = ranking_agent.calculate_match_score(
            user_skills="Python, TensorFlow, PyTorch",
            required_skills="Python, TensorFlow, PyTorch"
        )
        assert score > 0.9  # Should be high for exact match
    
    def test_match_score_partial_match(self, ranking_agent):
        """Test match score with partial skill match"""
        score = ranking_agent.calculate_match_score(
            user_skills="Python, Java",
            required_skills="Python, TensorFlow, PyTorch"
        )
        assert 0.5 < score < 0.9  # Medium score for partial match
    
    def test_match_score_no_match(self, ranking_agent):
        """Test match score with no skill match"""
        score = ranking_agent.calculate_match_score(
            user_skills="Java, C++",
            required_skills="Python, TensorFlow"
        )
        assert score <= 0.5  # Low score for no match
    
    def test_urgency_level_critical(self, ranking_agent):
        """Test urgency level for critical job"""
        urgency = ranking_agent.get_urgency_level(0.90, 0.85)
        assert urgency == "critical"
    
    def test_urgency_level_high(self, ranking_agent):
        """Test urgency level for high priority job"""
        urgency = ranking_agent.get_urgency_level(0.80, 0.70)
        assert urgency == "high"
    
    def test_urgency_level_normal(self, ranking_agent):
        """Test urgency level for normal job"""
        urgency = ranking_agent.get_urgency_level(0.60, 0.50)
        assert urgency == "normal"
    
    def test_urgency_level_low(self, ranking_agent):
        """Test urgency level for low priority job"""
        urgency = ranking_agent.get_urgency_level(0.40, 0.30)
        assert urgency == "low"
    
    def test_rank_job_complete(self, ranking_agent):
        """Test complete job ranking"""
        job_data = {
            "posted_at": datetime.utcnow(),
            "applicant_count": 10,
            "relevance_score": 0.95,
            "required_skills": "Python, TensorFlow"
        }
        
        user_preferences = {
            "skills": "Python, TensorFlow, PyTorch"
        }
        
        result = ranking_agent.rank_job(job_data, user_preferences)
        
        assert "freshness_score" in result
        assert "competition_score" in result
        assert "relevance_score" in result
        assert "match_score" in result
        assert "priority_score" in result
        assert "urgency_level" in result
        
        # All scores should be between 0-1
        assert 0 <= result["freshness_score"] <= 1
        assert 0 <= result["competition_score"] <= 1
        assert 0 <= result["match_score"] <= 1
        assert 0 <= result["priority_score"] <= 1
