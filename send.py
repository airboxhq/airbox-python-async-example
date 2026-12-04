import asyncio
import os

from airboxhq import AsyncAirbox


async def main():
    async with AsyncAirbox(api_key=os.environ["AIRBOX_API_KEY"]) as client:
        data = await client.messages.send_text(
            to="+77011234567",
            body="Hello! Your order #1042 is ready, and you can pick it up today until 8 pm.",
            channel="whatsapp",
            idempotency_key="order-1042",
        )
        print(data)


asyncio.run(main())
