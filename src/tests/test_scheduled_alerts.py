import asyncio
from datetime import date, datetime, timezone
from unittest.mock import AsyncMock, call, patch

import bot


async def main():
    # 14:00 in Ljubljana.
    now = datetime(2026, 10, 26, 13, 0, tzinfo=timezone.utc)
    day = date(2026, 10, 26)

    subscriptions = [
        {
            "telegram_user_id": user_id,
            "chat_id": user_id,
            "alert_time": "20:00:00" if user_id == 1 else "12:00:00",
            "alert_timezone": "Europe/Ljubljana",
        }
        for user_id in range(1, 5)
    ]

    fake_bot = object()

    with (
        patch.object(bot, "load_active_subscriptions", return_value=subscriptions),
        patch.object(bot, "datetime") as clock,
        patch.object(
            bot,
            "claim_daily_alert",
            side_effect=[None, "token-3", "token-4"],
        ) as claim,
        patch.object(bot, "complete_daily_alert") as complete,
        patch.object(
            bot,
            "send_jobs_to_user",
            new_callable=AsyncMock,
            side_effect=[True, False],
        ) as send,
    ):
        clock.now.return_value = now

        await bot.send_new_jobs(fake_bot)

        # User 1 is too early; users 2–4 are due.
        assert claim.call_args_list == [
            call(2, day),
            call(3, day),
            call(4, day),
        ]

        # User 2 couldn't claim, so only 3 and 4 get checked.
        assert send.await_args_list == [
            call(fake_bot, 3, 3, day, "token-3"),
            call(fake_bot, 4, 4, day, "token-4"),
        ]

        # User 3 succeeded; user 4 failed.
        complete.assert_called_once_with(3, day, "token-3")

    print("Scheduled-alert checks passed.")


if __name__ == "__main__":
    asyncio.run(main())
