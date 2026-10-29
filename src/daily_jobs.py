import asyncio

from bot import send_new_jobs, token
from telegram import Bot
from telegram.request import HTTPXRequest


async def main():
    # more time to connect and respond before timing out
    request = HTTPXRequest(
        connect_timeout=20,
        read_timeout=30,
    )

    async with Bot(token=token, request=request) as bot:
        await send_new_jobs(bot)


if __name__ == "__main__":
    asyncio.run(main())
