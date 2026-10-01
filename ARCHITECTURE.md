# Architecture and Development Plan

## Components

- **Knowledge base:** reviewed JSON records with topic, guidance, source, and URL.
- **Ollama service:** the backend sends prompts and bounded conversation history to the configured local Ollama model.
- **Retrieval service:** token-overlap search supplies optional source-backed context; it does not limit valid questions.
- **Safety layer:** empty-input handling and refusal for offensive requests are enforced before the model is called.
- **Web layer:** Flask serves the browser UI and JSON endpoints.
- **Notebook layer:** imports the same service used by the web app for reproducible demonstration.

## Development stages

1. Define awareness scope and responsible-use boundaries.
2. Gather and review authoritative sources.
3. Implement retrieval as optional source context and a local Ollama response path.
4. Add safety handling before model generation.
6. Add Flask UI and API.
7. Validate locally, then package with Docker.
8. Before deployment, add authentication, rate limiting, monitoring, privacy review, and a content update process.

## AI/NLP recommendations

Ollama provides the local LLM response path. The system prompt sets educational and defensive boundaries, while the backend refusal check remains outside the model. The browser talks only to Flask; Flask talks to Ollama at `http://localhost:11434` by default.

## Testing strategy

Unit tests cover optional reference retrieval, local-model history forwarding, refusal, and Flask error handling. Evaluate with legitimate out-of-knowledge-base questions, follow-ups, and harmful-request refusal checks.
