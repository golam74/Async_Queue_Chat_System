from app.queue_manager import add_message, queue_size
from app.logger import logger


async def producer(user: str, message: str):

    await add_message(user, message)

    logger.info(f"{user} added message")

    logger.info(f"Queue Size : {queue_size()}")