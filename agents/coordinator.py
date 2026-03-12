from research_agent import research_agent
from math_agent import math_agent

async def coordinator(question):

    if any(char.isdigit() for char in question):
        agent = await math_agent()
    else:
        agent = await research_agent()

    response = await agent.ainvoke(
        {"messages": question}
    )

    return response