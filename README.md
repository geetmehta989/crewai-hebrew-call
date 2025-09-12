## CrewAI Hebrew Support Call (Agent-to-Agent)

This project simulates an end-to-end customer support call in Hebrew using CrewAI with guardrails. It includes:
- Nikud agent (adds phonetic guidance using Phonikud)
- Text-to-Speech agent (creates audio from Hebrew text)
- Speech-to-Text agent (transcribes audio)
- Customer Service agent (orchestrates the support flow)
- Client agent (attempts to cancel TV subscription)
- Transcript agent (aggregates conversation transcripts)

### Stack
- Python, CrewAI (latest), litellm (LLM router)
- TTS: Chatterbox adapter (placeholder) with Coqui TTS fallback
- STT: Whisper / faster-whisper
- Nikud: Phonikud adapter with pass-through fallback

### Quickstart
1) Create and activate a venv
```bash
python3 -m venv .venv && source .venv/bin/activate
```

2) Install dependencies
```bash
pip install -r requirements.txt
```

3) Configure environment
Copy `.env.example` to `.env` and set values:
```bash
cp .env.example .env
```

Important:
- LLMs via litellm: set `LITELLM_MODEL` and either `LITELLM_API_KEY`/`LITELLM_API_BASE` depending on your provider.
- For local open-source, try: `LITELLM_MODEL=ollama/llama3.1` and run an Ollama server.

4) Run the demo call
```bash
python run.py
```

Outputs will be in `data/outputs/`:
- Audio files per turn
- `transcript.jsonl` with full conversation

### Notes
- If Phonikud or Chatterbox arent
