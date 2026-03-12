import asyncio
from agents.coordinator import coordinator

async def main():

    question = input("Ask something: ")

    response = await coordinator(question)

    print("AI Response:")
    print(response)

asyncio.run(main())

