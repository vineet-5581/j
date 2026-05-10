import pytest
from datetime import datetime
from app.agents.classification_agent import ClassificationAgent

@pytest.fixture
def classification_agent():
    """Classification agent fixture"""
    return ClassificationAgent()

class TestClassificationAgent:
    """Test Classification Agent"""
    
    def test_agent_initialization(self, classification_agent):
        """Test agent initializes correctly"""
        assert classification_agent is not None
        assert classification_agent.AIML_CATEGORIES is not None
    
    def test_content_hash_generation(self, classification_agent):
        """Test content hash generation for deduplication"""
        hash1 = classification_agent.generate_content_hash(
            "ML Engineer", "Tech Corp", "Remote"
        )
        hash2 = classification_agent.generate_content_hash(
            "ML Engineer", "Tech Corp", "Remote"
        )
        
        assert hash1 == hash2
        assert len(hash1) == 64  # SHA256
    
    def test_is_technical_role_positive(self, classification_agent):
        """Test technical role detection - positive case"""
        assert classification_agent.is_technical_role("Machine Learning Engineer")
        assert classification_agent.is_technical_role("Data Scientist")
        assert classification_agent.is_technical_role("Software Engineer")
    
    def test_is_technical_role_negative(self, classification_agent):
        """Test technical role detection - negative case"""
        assert not classification_agent.is_technical_role("Sales Representative")
        assert not classification_agent.is_technical_role("HR Manager")
        assert not classification_agent.is_technical_role("Recruiter")
    
    def test_categorize_aiml_valid(self, classification_agent):
        """Test AI/ML categorization with valid roles"""
        result = classification_agent.categorize_aiml("Machine Learning Engineer")
        assert result is not None
        assert result[0] == "ML Engineer"
        assert 0 <= result[1] <= 1  # Score between 0-1
    
    def test_categorize_aiml_invalid(self, classification_agent):
        """Test AI/ML categorization with invalid roles"""
        result = classification_agent.categorize_aiml("Sales Manager")
        assert result is None
    
    def test_is_aiml_relevant_true(self, classification_agent):
        """Test AI/ML relevance check - relevant job"""
        is_relevant, score, category = classification_agent.is_aiml_relevant(
            "Deep Learning Engineer",
            "Build neural networks"
        )
        assert is_relevant is True
        assert score > 0
        assert category is not None
    
    def test_is_aiml_relevant_false(self, classification_agent):
        """Test AI/ML relevance check - non-relevant job"""
        is_relevant, score, category = classification_agent.is_aiml_relevant(
            "Sales Representative",
            "Sell products"
        )
        assert is_relevant is False
        assert category is None
    
    def test_classify_job_complete(self, classification_agent):
        """Test complete job classification"""
        result = classification_agent.classify_job(
            job_title="NLP Engineer",
            company="AI Startup",
            location="Remote",
            description="Work on NLP models",
            required_skills="Python, PyTorch, Transformers"
        )
        
        assert "content_hash" in result
        assert "is_aiml_relevant" in result
        assert "relevance_score" in result
        assert "aiml_category" in result
        assert "is_technical" in result
        assert result["is_aiml_relevant"] is True
    
    def test_classify_job_deduplication(self, classification_agent):
        """Test deduplication via content hash"""
        result1 = classification_agent.classify_job(
            "ML Engineer", "Company A", "Remote"
        )
        result2 = classification_agent.classify_job(
            "ML Engineer", "Company A", "Remote"
        )
        
        assert result1["content_hash"] == result2["content_hash"]
