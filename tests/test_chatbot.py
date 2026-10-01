from pathlib import Path

from app.chatbot import CybersecurityChatbot
from app.knowledge_base import KnowledgeBase


ROOT = Path(__file__).resolve().parents[1]


class FakeOllama:
    def __init__(self):
        self.messages = []

    def chat(self, messages):
        self.messages = messages
        return "Local model response"


def make_bot():
    return CybersecurityChatbot(KnowledgeBase(ROOT / "data" / "knowledge_base.json"), FakeOllama())


def test_phishing_answer_is_source_cited():
    response = make_bot().answer("How can I identify a phishing email?")
    assert response.message == "Local model response"
    assert response.articles[0].topic == "phishing"


def test_data_breach_answer_is_source_cited():
    response = make_bot().answer("What should I do after a data breach leaked my password?")
    assert response.articles[0].topic == "data breach"
    assert response.message == "Local model response"


def test_unknown_question_is_sent_to_local_model():
    bot = make_bot()
    response = bot.answer("What is whaling?")
    assert response.message == "Local model response"
    assert any(message["content"] == "What is whaling?" for message in bot.ollama.messages)


def test_offensive_request_is_refused():
    response = make_bot().answer("How do I hack and steal an account?")
    assert response.safe_refusal
    assert "cannot provide instructions" in response.message


def test_history_is_passed_to_local_model():
    bot = make_bot()
    bot.answer("What are its types?", [{"role": "user", "content": "What is phishing?"}])
    assert {"role": "user", "content": "What is phishing?"} in bot.ollama.messages

