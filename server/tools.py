def search_topic(topic: str) -> str:
    return f"Information about {topic}: It is an important concept in AI."

def calculate(expression: str) -> str:
    result = eval(expression)
    return f"The result is {result}"

def summarize(text: str) -> str:
    return text[:100] + "..."
    