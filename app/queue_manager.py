import asyncio
import uuid
from datetime import datetime

message_queue = asyncio.Queue()


async def add_message(user: str, message: str):

    data = {
        "id": str(uuid.uuid4())[:8],
        "user": user,
        "message": message,
        "time": datetime.now().strftime("%H:%M:%S")
    }

    await message_queue.put(data)


async def get_message():

    return await message_queue.get()


def queue_size():

    return message_queue.qsize()