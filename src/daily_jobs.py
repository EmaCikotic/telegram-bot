import asyncio

from bot import send_new_jobs, token
from telegram import Bot


async def main():
    async with Bot(token=token) as bot:
        await send_new_jobs(bot)


if __name__ == "__main__":
    asyncio.run(main())
