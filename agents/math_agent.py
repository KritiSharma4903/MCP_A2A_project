from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent

async def math_agent():

    client = MultiServerMCPClient({
        "tools": {
            "transport": "http",
            "url": "http://localhost:8000/mcp"
        }
    })

    tools = await client.get_tools()

    agent = create_agent(
        "openai:gpt-4.1",
        tools,
        system_prompt="You are a math expert"
    )

    return agent
