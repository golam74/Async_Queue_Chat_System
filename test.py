import asyncio

from app.producer import producer
from app.consumer import consumer


async def main():

    while True:

        prompt = input("You : ")

        if prompt.lower() == "exit":
            break

        await producer("Golam", prompt)

        response = await consumer()

        print("\nAI :", response)
        print()


asyncio.run(main())