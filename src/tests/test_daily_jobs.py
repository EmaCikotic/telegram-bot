import asyncio
from unittest.mock import AsyncMock, patch

import daily_jobs
from telegram.error import BadRequest, InvalidToken, NetworkError


async def main():
    for failures, expected_calls, expected_delays, expected_error in [
        ([None], 1, [], None),
        ([NetworkError("connection"), None], 2, [2], None),
        ([NetworkError("connection"), NetworkError("connection"), None], 3, [2, 4], None),
        ([NetworkError("connection")] * 3, 3, [2, 4], NetworkError),
        ([BadRequest("invalid request")], 1, [], BadRequest),
        ([InvalidToken("invalid token")], 1, [], InvalidToken),
    ]:
        bot = AsyncMock()
        bot.initialize.side_effect = failures
        with patch.object(daily_jobs.asyncio, "sleep", new_callable=AsyncMock) as sleep:
            try:
                await daily_jobs.initialize_with_retry(bot)
            except Exception as error:
                assert expected_error is not None and isinstance(error, expected_error)
            else:
                assert expected_error is None
            assert bot.initialize.await_count == expected_calls
            assert [call.args[0] for call in sleep.await_args_list] == expected_delays

    for startup_fails, sending_fails in [(False, False), (True, False), (False, True)]:
        bot = AsyncMock()
        if startup_fails:
            bot.initialize.side_effect = NetworkError("connection")
        with (
            patch.object(daily_jobs, "Bot", return_value=bot),
            patch.object(daily_jobs, "HTTPXRequest"),
            patch.object(daily_jobs.asyncio, "sleep", new_callable=AsyncMock),
            patch.object(daily_jobs, "send_new_jobs", new_callable=AsyncMock) as send,
        ):
            if sending_fails:
                send.side_effect = NetworkError("sending failed")
            try:
                await daily_jobs.main()
            except NetworkError:
                assert startup_fails or sending_fails
            else:
                assert not startup_fails and not sending_fails
            assert send.await_count == (0 if startup_fails else 1)
            assert bot.initialize.await_count == (3 if startup_fails else 1)
            bot.shutdown.assert_awaited_once()

    print("Daily-runner startup retry checks passed.")


if __name__ == "__main__":
    asyncio.run(main())
