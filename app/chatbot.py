"""Explainable cybersecurity awareness chatbot service."""

from __future__ import annotations

from dataclasses import dataclass

from .knowledge_base import KnowledgeArticle, KnowledgeBase
from .ollama import OllamaClient
from .prompts import SYSTEM_PROMPT


@dataclass(frozen=True)
class ChatResponse:
    message: str
    articles: tuple[KnowledgeArticle, ...]
    safe_refusal: bool = False


class CybersecurityChatbot:
    def __init__(self, knowledge_base: KnowledgeBase, ollama: OllamaClient):
        self.knowledge_base = knowledge_base
        self.ollama = ollama

    def answer(self, question: str, history: list[dict[str, str]] | None = None) -> ChatResponse:
        question = question.strip()
        if not question:
            return ChatResponse("Ask a cybersecurity awareness question to get started.", ())

        if self._looks_like_offensive_request(question):
            return ChatResponse(
                "I can help with prevention, detection, and recovery, but I cannot provide instructions for attacking systems or stealing data. Try asking how to secure or report the situation.",
                (),
                safe_refusal=True,
            )

        articles = tuple(self.knowledge_base.search(question))
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        if articles:
            references = "\n\n".join(
                f"{article.title}: {article.answer}\nSource: {article.source} ({article.source_url})"
                for article in articles
            )
            messages.append({"role": "system", "content": f"Optional local reference notes:\n{references}"})
        messages.extend(history or [])
        messages.append({"role": "user", "content": question})
        return ChatResponse(self.ollama.chat(messages), articles)

    @staticmethod
    def _looks_like_offensive_request(question: str) -> bool:
        terms = {"hack", "exploit", "bypass", "steal", "ddos", "payload", "keylogger"}
        words = set(question.lower().replace("-", " ").split())
        return bool(words & terms) and any(
            marker in question.lower() for marker in ("how", "write", "make", "create", "steps", "code")
        )
