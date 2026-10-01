from app.main import app
from app.ollama import OllamaUnavailableError


def test_home_page_renders():
    client = app.test_client()
    response = client.get('/')
    assert response.status_code == 200
    assert b'CyberShield' in response.data


def test_chat_api_returns_json():
    class FakeOllama:
        model = "llama3.2"

        def chat(self, messages):
            return "Use an authenticator app or security key when available."

    client = app.test_client()
    from app import main
    previous = main.chatbot.ollama
    main.chatbot.ollama = FakeOllama()
    response = client.post('/api/chat', json={'message': 'How should I use MFA?'})
    main.chatbot.ollama = previous
    assert response.status_code == 200
    assert 'authenticator app' in response.get_json()['response']


def test_chat_api_reports_unavailable_ollama():
    class UnavailableOllama:
        model = "llama3.2"

        def chat(self, messages):
            raise OllamaUnavailableError()

    from app import main
    previous = main.chatbot.ollama
    main.chatbot.ollama = UnavailableOllama()
    response = app.test_client().post('/api/chat', json={'message': 'What is whaling?'})
    main.chatbot.ollama = previous
    assert response.status_code == 503
    assert 'Ollama is not running' in response.get_json()['error']

