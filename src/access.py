import asyncio

from localization.translations import translate
from storage.database import get_database
from storage.language_storage import load_user_language


def is_registered_user(update):
    if (
        update.effective_chat is None
        or update.effective_user is None
        or update.effective_chat.type != "private"
    ):
        return False

    result = (
        get_database()
        .table("bot_users")
        .select("telegram_user_id")
        .eq("telegram_user_id", update.effective_user.id)
        .execute()
    )
    return bool(result.data)


async def require_registered_user(update):
    allowed = await asyncio.to_thread(is_registered_user, update)
    if allowed:
        return True

    user_language = "en"
    if update.effective_user is not None:
        user_language = await asyncio.to_thread(
            load_user_language, update.effective_user.id
        )

    message = translate(user_language, "registration_required")
    if update.callback_query:
        await update.callback_query.answer(message, show_alert=True)
    elif update.effective_message:
        await update.effective_message.reply_text(message)
    return False
