import aio_pika
import aio_pika.abc
from services import settings


async def send_message(payload: str):
    connection: aio_pika.abc.AbstractRobustConnection = await aio_pika.connect_robust(
        settings.rabbitmq_url
    )

    routing_key = "test_queue"

    channel: aio_pika.abc.AbstractChannel = await connection.channel()

    await channel.default_exchange.publish(
        aio_pika.Message(body=payload.encode()),
        routing_key=routing_key,
    )

    await connection.close()
