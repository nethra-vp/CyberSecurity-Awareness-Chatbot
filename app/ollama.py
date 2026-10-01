"""Small client for Ollama's local chat API."""

from __future__ import annotations

import json
from dataclasses import dataclass
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


class OllamaError(Exception):
    """Base exception for a failed Ollama request."""


class OllamaUnavailableError(OllamaError):
    """Ollama cannot be reached at its configured local endpoint."""


class OllamaModelNotFoundError(OllamaError):
    """The configured Ollama model is not installed."""


@dataclass(frozen=True)
class OllamaClient:
    base_url: str
    model: str
    timeout: float = 120.0

    def chat(self, messages: list[dict[str, str]]) -> str:
        payload = json.dumps({"model": self.model, "messages": messages, "stream": False}).encode()
        request = Request(
            f"{self.base_url.rstrip('/')}/api/chat",
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urlopen(request, timeout=self.timeout) as response:
                data = json.loads(response.read().decode("utf-8"))
        except HTTPError as error:
            if error.code == 404:
                raise OllamaModelNotFoundError from error
            raise OllamaError from error
        except URLError as error:
            raise OllamaUnavailableError from error
        except TimeoutError as error:
            raise OllamaUnavailableError from error
        except (UnicodeDecodeError, json.JSONDecodeError) as error:
            raise OllamaError("Ollama returned an invalid response.") from error

        content = data.get("message", {}).get("content")
        if not isinstance(content, str) or not content.strip():
            raise OllamaError("Ollama returned an invalid response.")
        return content.strip()
