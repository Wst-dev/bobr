import asyncio
from uuid import UUID
import aio_pika
import aio_pika.abc
from db.actions import TaskActions
from db import StatusEnum, get_session
from services import settings
from services.task_handler import task_proces


class Consumer:
    def __init__(self):
        self.connection: aio_pika.abc.AbstractRobustConnection | None = None
        self.channel: aio_pika.abc.AbstractChannel | None = None
        self.queue: aio_pika.abc.AbstractQueue | None = None

    async def _connect(self):
        max_retries = 10
        retry_delay = 5

        for attempt in range(max_retries):
            try:
                self.connection = await aio_pika.connect_robust(settings.rabbitmq_url)
                self.channel = await self.connection.channel()
                self.queue = await self.channel.declare_queue(
                    "test_queue", auto_delete=True
                )
                return
            except Exception as e:
                if attempt < max_retries - 1:
                    await asyncio.sleep(retry_delay)
                else:
                    raise

    async def _process_message(
        self,
        message: aio_pika.abc.AbstractIncomingMessage,
    ):
        async with message.process():
            async for session in get_session():
                task_actions = TaskActions(session)
                task_id = UUID(message.body.decode())
                await task_actions.update_task_status(task_id, StatusEnum.IN_PROGRESS)
                result = task_proces(task_id)

                if result:
                    await task_actions.update_task_status(
                        task_id, StatusEnum.DONE, result
                    )
                else:
                    await task_actions.update_task_status(task_id, StatusEnum.FAILED)

    async def run(self):
        await self._connect()
        print("Consumer is waiting for messages...")
        await self.queue.consume(self._process_message)
        try:
            await asyncio.Future()
        finally:
            if self.connection:
                await self.connection.close()
