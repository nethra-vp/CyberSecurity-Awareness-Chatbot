# CyberShield Awareness Chatbot

A college-level cybersecurity awareness assistant built with Python, Flask, a local source-cited knowledge base, and a notebook demo.

## Architecture

```mermaid
flowchart LR
  U[Browser or Notebook] --> W[Flask Web/API Layer]
  W --> C[Explainable Chatbot Service]
  C --> K[(Source-cited JSON Knowledge Base)]
```

The chatbot uses deterministic keyword retrieval so every answer can be traced to a known article. An LLM can be added later as a rewrite layer, but it must not replace retrieval, citations, refusal rules, or human escalation.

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
3. Add semantic search with a small open-source embedding model only after measuring keyword-search limitations.
4. Add authentication, rate limiting, structured audit logs, and privacy controls before real users.
5. Deploy behind HTTPS using a production WSGI server and a managed secret store.

## Limitations

This is awareness education, not a malware scanner, forensic tool, legal service, or incident-response system. It does not inspect uploaded messages or browse the internet. The knowledge base can become outdated and requires human review. Never enter passwords, MFA codes, private keys, or sensitive incident details into a demo deployment.

## Viva questions

- Why is retrieval with citations safer than unconstrained generation for awareness advice?
- How does the chatbot avoid fabricating an answer?
- Why should HTTPS not be treated as proof that a website is legitimate?
- How would you evaluate precision and recall for intent retrieval?
- What controls are required before deploying this beyond a classroom?
- How would you add an LLM without allowing prompt injection to override safety rules?
- Why are offline backups important for ransomware recovery?
