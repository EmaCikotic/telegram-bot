import asyncio

from access import require_registered_user
from localization.translations import translate
from storage.language_storage import load_user_language
from telegram import Update
from telegram.ext import ContextTypes


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await require_registered_user(update):
        return

    user_language = await asyncio.to_thread(
        load_user_language,
        update.effective_user.id,
    )

    await update.effective_message.reply_text(
        translate(user_language, "help")
        )
