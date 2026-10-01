# CyberShield Awareness Chatbot

A college-level cybersecurity awareness assistant built with Python, Flask, Ollama, a local source-cited knowledge base, and a notebook demo.

## Architecture

```mermaid
flowchart LR
  U[Browser or Notebook] --> W[Flask Web/API Layer]
  W --> C[CyberShield Chatbot Service]
  C --> O[Local Ollama API]
  C --> K[(Optional JSON Reference Context)]
```

The Flask backend sends user messages to a local Ollama model. Matching entries from `data/knowledge_base.json` are included as optional source context, but do not restrict the model to those topics. This lets the chatbot explain legitimate cybersecurity concepts that are not in the JSON while retaining locally curated guidance when it is relevant.

## Set up Ollama

1. Install Ollama from [ollama.com](https://ollama.com/).
2. Download the default model:

   ```powershell
   ollama pull llama3.2
   ```

3. Start Ollama if it is not already running as a background service:

   ```powershell
   ollama serve
   ```

4. Optionally test it directly:

   ```powershell
   ollama run llama3.2
   ```

The app reads its local-only configuration from `.env`:

```env
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2
```

Use `.env.example` as a safe template. `.env` is excluded from Git and contains no API key.

## Run locally

```powershell
C:/Users/prabh/AppData/Local/Programs/Python/Python312/python.exe -m pip install -r requirements.txt
C:/Users/prabh/AppData/Local/Programs/Python/Python312/python.exe -m flask --app app.main run --debug
```

Open `http://127.0.0.1:5000`. Run tests with:

```powershell
C:/Users/prabh/AppData/Local/Programs/Python/Python312/python.exe -m pytest -q
```

For the notebook, open `notebooks/cybersecurity_chatbot_demo.ipynb` from the project root.

## Suggested next steps

1. Expand the knowledge base with reviewed sources from CISA, NIST, FTC, and the user's institution.
2. Add a citation review workflow and version every article.
3. Add authentication, rate limiting, structured audit logs, and privacy controls before real users.
4. Deploy behind HTTPS using a production WSGI server; keep Ollama bound to localhost unless a secure deployment design requires otherwise.

## Limitations

This is awareness education, not a malware scanner, forensic tool, legal service, or incident-response system. The local model can make mistakes, and the knowledge base can become outdated; verify important guidance with an authoritative source. Never enter passwords, MFA codes, private keys, or sensitive incident details into a demo deployment.
