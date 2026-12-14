from types import SimpleNamespace
from app.services.relevance_engine import score_agent

def test_bajaj_should_not_match_food_offer():
    post = SimpleNamespace(content="5% discount on food deliveries during Diwali", category="offers")
    agent = SimpleNamespace(description="Motorcycles and automobiles")
    score = score_agent(post, agent, ["Motorcycles", "Automobiles"], ["automobiles", "mobility"])
    assert score < 0.45

def test_phonepe_matches_payment_offer():
    post = SimpleNamespace(content="UPI cashback and digital payment merchant offer", category="offers")
    agent = SimpleNamespace(description="UPI payments and cashback")
    score = score_agent(post, agent, ["UPI", "Cashback", "Digital Payments"], ["payments", "offers"])
    assert score > 0.45
