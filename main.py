import asyncio

from app.consumer import consumer
from app.producer import producer


async def producer_loop():

    while True:

        prompt = await asyncio.to_thread(input, "\nYou : ")

        if prompt.lower() == "exit":
            break

        if not prompt.strip():
            continue

        await producer("Golam", prompt)


async def main():

    worker = asyncio.create_task(
        consumer("Worker-1")
    )

    try:

        await producer_loop()

    except KeyboardInterrupt:

        print("\nShutting Down...")

    finally:

        worker.cancel()

        await asyncio.gather(
            worker,
            return_exceptions=True
        )


if __name__ == "__main__":

    asyncio.run(main())