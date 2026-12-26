import asyncio
import logging

from bot import send_new_jobs, token
from telegram import Bot
from telegram.error import BadRequest, NetworkError
from telegram.request import HTTPXRequest

logger = logging.getLogger(__name__)


async def initialize_with_retry(bot):
    # Retry the connection before any job alerts are sent
    for attempt in range(1, 4):
        try:
            await bot.initialize()
            return #oncer the connection succeeds exit the function

        except BadRequest:
            raise #stop the run if all attemps fail

        except NetworkError as error:
            if attempt == 3:
                logger.error("Could not connect to Telegram after 3 attempts.")
                raise

            delay = 2**attempt

            logger.warning(
                "Telegram connection failed (%s). Retrying in %s seconds.",
                type(error).__name__,
                delay,
            )

            await asyncio.sleep(delay)


async def main():
    request = HTTPXRequest(
        connect_timeout=20,
        read_timeout=30,
    )

    bot = Bot(token=token, request=request)

    try:
        await initialize_with_retry(bot)
        await send_new_jobs(bot)
    finally:
        await bot.shutdown()


if __name__ == "__main__":
    asyncio.run(main())
