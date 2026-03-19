from openai import OpenAI

MODEL = "qwen3:4b"

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",
)
