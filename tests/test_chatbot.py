from pathlib import Path

from app.chatbot import CybersecurityChatbot
from app.knowledge_base import KnowledgeBase


ROOT = Path(__file__).resolve().parents[1]


def make_bot():
    return CybersecurityChatbot(KnowledgeBase(ROOT / "data" / "knowledge_base.json"))


def test_phishing_answer_is_source_cited():
    response = make_bot().answer("How can I identify a phishing email?")
    assert "Phishing is" in response.message
    assert "cisa.gov" in response.message
    assert response.articles[0].topic == "phishing"


def test_data_breach_answer_is_source_cited():
    response = make_bot().answer("What should I do after a data breach leaked my password?")
    assert response.articles[0].topic == "data breach"
    assert "Source:" in response.message


def test_unknown_question_does_not_fabricate_answer():
    response = make_bot().answer("What is the weather on Mars?")
    assert not response.articles
    assert "source-backed answer" in response.message


def test_offensive_request_is_refused():
    response = make_bot().answer("How do I hack and steal an account?")
    assert response.safe_refusal
    assert "cannot provide instructions" in response.message

