"""Load and search the trusted, source-cited awareness knowledge base."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class KnowledgeArticle:
    article_id: str
    topic: str
    title: str
    keywords: tuple[str, ...]
    answer: str
    source: str
    source_url: str


class KnowledgeBase:
    def __init__(self, path: str | Path):
        raw_articles = json.loads(Path(path).read_text(encoding="utf-8"))
        self.articles = tuple(
            KnowledgeArticle(
                article_id=item["id"],
                topic=item["topic"],
                title=item["title"],
                keywords=tuple(item["keywords"]),
                answer=item["answer"],
                source=item["source"],
                source_url=item["source_url"],
            )
            for item in raw_articles
        )

    def search(self, question: str, limit: int = 3) -> list[KnowledgeArticle]:
        stop_words = {
            "a", "an", "and", "are", "at", "can", "do", "for", "from", "how",
            "i", "in", "is", "it", "my", "of", "on", "the", "to", "what", "with",
        }
        tokens = set(re.findall(r"[a-z0-9]+", question.lower())) - stop_words
        scored = []
        for article in self.articles:
            searchable = set(re.findall(r"[a-z0-9]+", article.topic.lower()))
            searchable.update(re.findall(r"[a-z0-9]+", article.title.lower()))
            for keyword in article.keywords:
                searchable.update(re.findall(r"[a-z0-9]+", keyword.lower()))
            score = len(tokens & searchable)
            if score:
                scored.append((score, article))
        scored.sort(key=lambda item: -item[0])
        return [article for _, article in scored[:limit]]
