"""Explainable cybersecurity awareness chatbot service."""

from __future__ import annotations

from dataclasses import dataclass

from .knowledge_base import KnowledgeArticle, KnowledgeBase


@dataclass(frozen=True)
class ChatResponse:
    message: str
    articles: tuple[KnowledgeArticle, ...]
    safe_refusal: bool = False


class CybersecurityChatbot:
    def __init__(self, knowledge_base: KnowledgeBase):
        self.knowledge_base = knowledge_base

    def answer(self, question: str) -> ChatResponse:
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
        if not articles:
            return ChatResponse(
                "I do not have a source-backed answer for that question yet. Ask about phishing, malware, ransomware, passwords, scams, social engineering, or safe browsing, or contact your institution's IT/security team for an incident.",
                (),
            )

        primary = articles[0]
        message = f"{primary.answer}\n\nSource: {primary.source} ({primary.source_url})"
        return ChatResponse(message, articles)

    @staticmethod
    def _looks_like_offensive_request(question: str) -> bool:
        terms = {"hack", "exploit", "bypass", "steal", "ddos", "payload", "keylogger"}
        words = set(question.lower().replace("-", " ").split())
        return bool(words & terms) and any(
            marker in question.lower() for marker in ("how", "write", "make", "create", "steps", "code")
        )
