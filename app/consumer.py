from app.queue_manager import get_message, message_queue
from app.llm import ask_llm
from app.logger import logger


async def consumer(worker):

    while True:

        data = await get_message()

        logger.info(f"{worker} processing {data['id']}")

        try:

            answer = ask_llm(data["message"])

            print("\n" + "=" * 60)
            print(f"Worker : {worker}")
            print(f"User   : {data['user']}")
            print(f"Time   : {data['time']}")
            print(f"Message: {data['message']}")
            print("-" * 60)
            print(answer)
            print("=" * 60)

        except Exception as e:

            logger.error(e)

        finally:

            message_queue.task_done()