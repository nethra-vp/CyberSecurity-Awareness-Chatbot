from app.main import app


def test_home_page_renders():
    client = app.test_client()
    response = client.get('/')
    assert response.status_code == 200
    assert b'CyberShield' in response.data


def test_chat_api_returns_json():
    client = app.test_client()
    response = client.post('/api/chat', json={'question': 'How should I use MFA?'})
    assert response.status_code == 200
    assert 'cisa.gov' in response.get_json()['message']

