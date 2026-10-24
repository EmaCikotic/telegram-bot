import asyncio
import os

from dotenv import load_dotenv
from storage.database import get_database

load_dotenv()
owner_user_id = os.getenv("OWNER_USER_ID")

if owner_user_id:
    print("Owner ID successfully read")
else:
    raise SystemExit("Missing OWNER_USER_ID. Add it to your .env file.")

owner_user_id = int(owner_user_id)



def is_registered_user(update):
    # Only allow private chats
    if update.effective_chat.type != "private":
        return False

    database = get_database()

    # Find the person in the registered users table.
    result = (
        database.table("bot_users")
        .select("telegram_user_id")
        .eq("telegram_user_id", update.effective_user.id)
        .execute()
    )

    return bool(result.data)


async def require_registered_user(update):
    allowed = await asyncio.to_thread(is_registered_user, update)

    if allowed:
        return True

    message = "Please send /start in a private chat first."

    if update.callback_query:
        await update.callback_query.answer(message, show_alert=True)
    else:
        await update.effective_message.reply_text(message)

    return False
