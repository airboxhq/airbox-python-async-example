import asyncio
import os

from airboxhq import AsyncAirbox


async def main():
    async with AsyncAirbox(api_key=os.environ["WHATSAPP_API_KEY"]) as client:
        data = await client.messages.send(
            to="+77011234567",
            channel="whatsapp",
            type="text",
            text={
                "body": "Hello! Your order #1042 is ready, and you can pick it up today until 8 pm.",
            },
            idempotency_key="order-1042",
        )
        print(data)


asyncio.run(main())
