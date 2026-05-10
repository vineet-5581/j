import pytest

@pytest.fixture
def high_priority_scores():
    """High priority job scores"""
    return {
        "freshness_score": 0.95,
        "competition_score": 0.8,
        "relevance_score": 0.98,
        "match_score": 0.85,
        "priority_score": 0.91,
        "urgency_level": "high"
    }

@pytest.fixture
def critical_priority_scores():
    """Critical priority job scores"""
    return {
        "freshness_score": 0.98,
        "competition_score": 0.9,
        "relevance_score": 0.99,
        "match_score": 0.95,
        "priority_score": 0.96,
        "urgency_level": "critical"
    }

@pytest.fixture
def low_priority_scores():
    """Low priority job scores"""
    return {
        "freshness_score": 0.3,
        "competition_score": 0.2,
        "relevance_score": 0.5,
        "match_score": 0.4,
        "priority_score": 0.35,
        "urgency_level": "low"
    }

@pytest.fixture
def normal_priority_scores():
    """Normal priority job scores"""
    return {
        "freshness_score": 0.6,
        "competition_score": 0.5,
        "relevance_score": 0.75,
        "match_score": 0.65,
        "priority_score": 0.64,
        "urgency_level": "normal"
    }
