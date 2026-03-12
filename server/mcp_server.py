from mcp.server.fastmcp import FastMCP
from sympy import sympify
from tavily import TavilyClient
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

# Initialize MCP server
mcp = FastMCP("AI Tools MCP Server")

# Initialize clients
tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# ---------------- CALCULATOR TOOL ----------------

@mcp.tool()
def calculate(expression: str) -> str:
    """Solve mathematical expressions"""

    try:
        result = sympify(expression)
        return f"Result: {result}"
    except Exception as e:
        return f"Error: {str(e)}"


# ---------------- WEB SEARCH TOOL ----------------

@mcp.tool()
def search_web(query: str) -> str:
    """Search the web using Tavily AI search"""

    try:
        response = tavily.search(
            query=query,
            search_depth="advanced",
            max_results=3
        )

        results = response.get("results", [])

        answer = ""

        for r in results:
            answer += f"{r['title']}\n{r['content']}\n\n"

        return answer if answer else "No results found."

    except Exception as e:
        return f"Search error: {str(e)}"


# ---------------- SUMMARIZE TOOL ----------------

@mcp.tool()
def summarize(text: str) -> str:
    """Summarize text using LLM"""

    try:
        response = groq_client.chat.completions.create(
            model="llama3-8b-8192",
            messages=[
                {
                    "role": "user",
                    "content": f"Summarize this text:\n{text}"
                }
            ]
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Summarization error: {str(e)}"


if __name__ == "__main__":
    mcp.run()


# mcp dev server/mcp_server.py