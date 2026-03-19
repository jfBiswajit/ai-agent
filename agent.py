import json
import logging
from config import client, MODEL
from tools import TOOLS, call_tool

logging.basicConfig(filename="agent.log", level=logging.INFO)


def run_agent_turn(messages: list) -> str:
    while True:
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tools=TOOLS,
            tool_choice="auto",
        )

        msg = response.choices[0].message
        finish_reason = response.choices[0].finish_reason

        logging.info(f"finish_reason={finish_reason} | content={msg.content}")

        if finish_reason == "tool_calls":
            messages.append({
                "role": "assistant",
                "content": msg.content,
                "tool_calls": [
                    {
                        "id": tc.id,
                        "type": "function",
                        "function": {
                            "name": tc.function.name,
                            "arguments": tc.function.arguments,
                        },
                    }
                    for tc in msg.tool_calls
                ],
            })

            for tool_call in msg.tool_calls:
                name = tool_call.function.name
                args = json.loads(tool_call.function.arguments)
                result = call_tool(name, args)
                print(f"  🔧 [{name}] args={args} → {result}")
                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": result,
                })

        else:
            final_answer = msg.content or ""
            messages.append({"role": "assistant", "content": final_answer})
            return final_answer


def main():
    print("=" * 55)
    print("  AI Agent  |  Powered by Ollama + qwen3:4b")
    print("=" * 55)
    print("Tools available: calculator")
    print("Type 'quit' or 'exit' to stop.\n")

    messages = [
        {
            "role": "system",
            "content": (
                "You are a helpful, concise AI assistant with access to tools. "
                "Always use tools when you need real data (current time, calculations, weather). "
                "Use the remember tool to save important facts the user shares. "
                "Think step by step before answering complex questions."
            ),
        }
    ]

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if not user_input:
            continue
        if user_input.lower() in ("quit", "exit"):
            print("Goodbye!")
            break

        messages.append({"role": "user", "content": user_input})
        print()
        answer = run_agent_turn(messages)
        print(f"\nAgent: {answer}\n")


if __name__ == "__main__":
    main()
