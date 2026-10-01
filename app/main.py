"""Flask web application for the awareness chatbot."""

from pathlib import Path
import os

from flask import Flask, jsonify, render_template, request
from dotenv import load_dotenv

from .chatbot import CybersecurityChatbot
from .knowledge_base import KnowledgeBase
from .ollama import OllamaClient, OllamaError, OllamaModelNotFoundError, OllamaUnavailableError

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")
app = Flask(
    __name__,
    template_folder=str(BASE_DIR / "templates"),
    static_folder=str(BASE_DIR / "static"),
)
chatbot = CybersecurityChatbot(
    KnowledgeBase(BASE_DIR / "data" / "knowledge_base.json"),
    OllamaClient(
        base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
        model=os.getenv("OLLAMA_MODEL", "llama3.2"),
    ),
)


@app.get("/")
def home():
    return render_template("index.html")


@app.post("/api/chat")
def chat():
    payload = request.get_json(silent=True) or {}
    message = payload.get("message", payload.get("question", ""))
    if not isinstance(message, str) or not message.strip():
        return jsonify({"error": "message must be a non-empty string"}), 400
    history = _valid_history(payload.get("history", []))
    if history is None:
        return jsonify({"error": "history must contain user or assistant messages"}), 400
    try:
        response = chatbot.answer(message, history)
    except OllamaUnavailableError:
        return jsonify({"error": "Ollama is not running. Please start Ollama and try again."}), 503
    except OllamaModelNotFoundError:
        model = chatbot.ollama.model
        return jsonify({"error": f"Ollama model '{model}' is not installed. Run: ollama pull {model}"}), 503
    except OllamaError:
        return jsonify({"error": "Ollama could not generate a response. Please try again."}), 502
    return jsonify({"response": response.message, "message": response.message, "safe_refusal": response.safe_refusal})


def _valid_history(value: object) -> list[dict[str, str]] | None:
    if not isinstance(value, list) or len(value) > 12:
        return None
    history = []
    for item in value:
        if not isinstance(item, dict) or item.get("role") not in {"user", "assistant"}:
            return None
        content = item.get("content")
        if not isinstance(content, str) or not content.strip() or len(content) > 4000:
            return None
        history.append({"role": item["role"], "content": content.strip()})
    return history

if __name__ == "__main__":
    app.run(debug=True)
