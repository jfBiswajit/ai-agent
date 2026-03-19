import math


def calculator(expression: str) -> str:
    safe_globals = {
        "__builtins__": {},
        "sqrt": math.sqrt,
        "abs": abs,
        "round": round,
        "pow": pow,
        "pi": math.pi,
        "e": math.e,
    }
    return str(eval(expression, safe_globals))


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Evaluates a math expression. Supports +,-,*,/,**, sqrt, abs, round, pow, pi, e.",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "A math expression, e.g. 'sqrt(144)' or '2 ** 10'",
                    }
                },
                "required": ["expression"],
            },
        },
    }
]

TOOL_REGISTRY = {
    "calculator": calculator,
}


def call_tool(name: str, args: dict) -> str:
    return TOOL_REGISTRY[name](**args)
