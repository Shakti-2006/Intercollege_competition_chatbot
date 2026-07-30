# BCA Inter-College Competition Info Chatbot

A simple AI chatbot that helps students fetch information about a BCA inter-college
competition — events, eligibility, registration process, dates, venue, and prizes —
through a chat interface. Powered by **Ollama** running the **llama3.2:latest** model,
with a **Flask + Bootstrap** frontend.

---

## Features

- Chat-based Q&A about the competition (events, rules, dates, fees, venue, contact info)
- Simple, responsive Bootstrap UI with chat bubbles
- Runs 100% locally — no external API keys or internet-based LLM calls required
- Reset button to start a fresh conversation
- Easy to customize with your own event details

---

## Project Structure

```
project/
│
├── app2.py                  # Flask backend (routes + Ollama integration)
└── templates/
    └── interclg.html        # Bootstrap chat UI
```

---

## Requirements

- Python 3.8+
- [Ollama](https://ollama.com/download) installed and running
- `llama3.2:latest` model pulled locally
- Python packages: `flask`, `ollama`

---

## Setup Instructions

### 1. Install Ollama
Download and install from [https://ollama.com/download](https://ollama.com/download).

### 2. Pull the model
```bash
ollama pull llama3.2:latest
```

### 3. Start the Ollama server (if not already running)
```bash
ollama serve
```
> On Mac/Windows, the Ollama desktop app usually starts this automatically.

### 4. Install Python dependencies
```bash
pip install flask ollama
```

### 5. Run the Flask app
```bash
python app2.py
```

### 6. Open in browser
```
http://127.0.0.1:5000
```

---

## Customizing Competition Details

Open `app2.py` and edit the `COMPETITION_INFO` dictionary near the top with your
actual event details:

```python
COMPETITION_INFO = {
    "name": "Inter-College BCA Tech Fest 2026",
    "organizing_college": "Your College Name Here",
    "events": [...],
    "eligibility": "...",
    "team_size": "...",
    "registration_process": "...",
    "registration_fee": "...",
    "important_dates": {...},
    "venue": "...",
    "prizes": "...",
    "contact": {...},
}
```

The bot uses this data to build its system prompt, so it always answers based on
your real competition info instead of guessing.

---

## How It Works

1. `app2.py` builds a system prompt from `COMPETITION_INFO` and sends it to the
   `llama3.2:latest` model via Ollama on startup.
2. The `/` route renders `interclg.html`, the chat UI.
3. When a student sends a message, the frontend calls the `/chat` endpoint via
   `fetch()`, which sends the conversation history to Ollama and returns the reply.
4. The `/reset` endpoint clears the conversation history to start fresh.

---

## Troubleshooting

| Issue | Fix |
|---|---|
| "Could not connect to Ollama server" | Run `ollama serve` or open the Ollama desktop app |
| "Model not found" | Run `ollama pull llama3.2:latest` |
| Chat feels slow on first message | Normal — the model loads into memory on first call |
| Page not loading | Ensure `interclg.html` is inside a `templates/` folder next to `app2.py` |

---

## Notes

- This demo uses a single **in-memory** chat history (shared across all users).
  For multi-user/production use, key the history by session ID (e.g. Flask sessions).
- No data is sent externally — everything runs locally through Ollama.

---

## License

Free to use and modify for educational/college project purposes.
