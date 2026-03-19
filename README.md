# AI Agent

A minimal AI agent built with Ollama to understand how agents work.

## How it works

1. Your message is sent to the LLM
2. If the LLM needs a tool, it calls it and loops back
3. Once satisfied, it returns a final answer

## Setup

```bash
ollama pull qwen3:4b
uv run agent.py
```

## Structure

| File | Purpose |
|------|---------|
| `agent.py` | Agent loop and REPL |
| `tools.py` | Tool definition and dispatch |
| `config.py` | LLM client and model config |
