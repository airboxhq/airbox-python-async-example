import asyncio
import os
import sys

from airboxhq import AirboxError, AsyncAirbox


async def main():
    async with AsyncAirbox(api_key=os.environ["AIRBOX_API_KEY"]) as client:
        try:
            data = await client.messages.send_text(
                to="+77011234567",
                body="Hello! Your order #1042 is ready, and you can pick it up today until 8 pm.",
                channel="whatsapp",
                idempotency_key="order-1042",
            )
        except AirboxError as error:
            sys.exit(str(error))
        print(data)


asyncio.run(main())
