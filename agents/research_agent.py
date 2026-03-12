from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

load_dotenv()

async def research_agent():

    llm = ChatGroq(
        model="llama-3.1-8b-instant",
        api_key=os.getenv("GROQ_API_KEY")
    )

    client = MultiServerMCPClient({
        "tools": {
            "transport": "http",
            "url": "http://localhost:8000/mcp"
        }
    })

    tools = await client.get_tools()

    agent = create_agent(
        llm,
        tools,
        system_prompt="You are a research expert"
    )

    return agent