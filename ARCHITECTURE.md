# Architecture and Development Plan

## Components

- **Knowledge base:** reviewed JSON records with topic, guidance, source, and URL.
- **Retrieval service:** token-overlap search ranks matching records deterministically.
- **Safety layer:** empty-input handling, unknown-topic fallback, and refusal for offensive requests.
- **Web layer:** Flask serves the browser UI and JSON endpoints.
- **Notebook layer:** imports the same service used by the web app for reproducible demonstration.

## Development stages

1. Define awareness scope and responsible-use boundaries.
2. Gather and review authoritative sources.
3. Implement retrieval and source citation.
4. Add safety handling and unknown-answer behavior.
6. Add Flask UI and API.
7. Validate locally, then package with Docker.
8. Before deployment, add authentication, rate limiting, monitoring, privacy review, and a content update process.

## AI/NLP recommendations

For a beginner-friendly progression, start with the current keyword baseline. Next, compare it with scikit-learn TF-IDF plus cosine similarity. If semantic matching is needed, evaluate a small Sentence Transformers model locally. Use an LLM only as a constrained answer composer over retrieved passages, with citations and a refusal policy enforced outside the model. Do not send sensitive user content to an external API without consent and institutional approval.

## Testing strategy

Unit tests cover retrieval, citations, unknown questions, refusal, and the Flask chat endpoint. Evaluate with a labeled set of questions using intent accuracy, citation presence, refusal accuracy, and harmful-answer rate.
