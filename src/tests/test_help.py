import asyncio
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch

from handlers import help_handlers
from localization.translations import TRANSLATIONS


async def test_registered_user(language):
    reply = AsyncMock()

    update = SimpleNamespace(
        effective_user=SimpleNamespace(id=123),
        effective_message=SimpleNamespace(reply_text=reply),
    )

    with (
        patch.object(
            help_handlers,
            "require_registered_user",
            new_callable=AsyncMock,
            return_value=True,
        ) as require_user,
        patch.object(
            help_handlers,
            "load_user_language",
            return_value=language,
        ) as load_language,
    ):
        await help_handlers.help_command(update, context=None)

        require_user.assert_awaited_once_with(update)
        load_language.assert_called_once_with(123)
        reply.assert_awaited_once_with(
            TRANSLATIONS[language]["help"]
        )


async def test_unregistered_user():
    reply = AsyncMock()

    update = SimpleNamespace(
        effective_user=SimpleNamespace(id=123),
        effective_message=SimpleNamespace(reply_text=reply),
    )

    with (
        patch.object(
            help_handlers,
            "require_registered_user",
            new_callable=AsyncMock,
            return_value=False,
        ) as require_user,
        patch.object(
            help_handlers,
            "load_user_language",
        ) as load_language,
    ):
        await help_handlers.help_command(update, context=None)

        require_user.assert_awaited_once_with(update)
        load_language.assert_not_called()
        reply.assert_not_awaited()


async def main():
    await test_registered_user("en")
    await test_registered_user("sl")
    await test_unregistered_user()

    print("Help command checks passed.")


if __name__ == "__main__":
    asyncio.run(main())