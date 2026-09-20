"""Flask web application for the awareness chatbot."""

from pathlib import Path

from flask import Flask, jsonify, render_template, request

from .chatbot import CybersecurityChatbot
from .knowledge_base import KnowledgeBase

BASE_DIR = Path(__file__).resolve().parent.parent
app = Flask(
    __name__,
    template_folder=str(BASE_DIR / "templates"),
    static_folder=str(BASE_DIR / "static"),
)
chatbot = CybersecurityChatbot(KnowledgeBase(BASE_DIR / "data" / "knowledge_base.json"))


@app.get("/")
def home():
    return render_template("index.html")


@app.post("/api/chat")
def chat():
    payload = request.get_json(silent=True) or {}
    response = chatbot.answer(str(payload.get("question", "")))
    return jsonify({"message": response.message, "safe_refusal": response.safe_refusal})

if __name__ == "__main__":
    app.run(debug=True)
