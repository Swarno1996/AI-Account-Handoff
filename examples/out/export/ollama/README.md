# Ollama package

1. Install Ollama and pull the base model: `ollama pull llama3.1:8b`
2. Create the model with the transferred rules and key lessons:
   `ollama create handoff -f Modelfile`
3. Chat: `ollama run handoff`
4. For questions that need the detailed knowledge, use retrieval over
   `knowledge.jsonl`: `python3 ask.py "your question"` (no extra packages).
   Any RAG tool or the Observer graph can also index the file directly.

Change `FROM` in the Modelfile to use another local model. Nothing in this
folder executes on its own; ask.py only talks to localhost:11434.
