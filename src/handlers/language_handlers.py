import asyncio

from access import require_registered_user
from handlers.command_menu import update_command_menu
from localization.translations import translate
from storage.language_storage import load_user_language, save_user_language
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import ContextTypes

SOURCE_CHOICES = {
    "both": ["studentski-servis", "mjob"],
    "studentski-servis": ["studentski-servis"],
    "mjob": ["mjob"],
}


async def language(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await require_registered_user(update):
        return

    user_language = await asyncio.to_thread(
        load_user_language, update.effective_user.id
    )

    # buttons to choose the language
    keyboard = [
        [InlineKeyboardButton(text="English", callback_data="language:en")],
        [
            InlineKeyboardButton(
                text="Slovenian",
                callback_data="language:sl",
            )
        ],
    ]

    await update.effective_message.reply_text(
        translate(user_language, "choose_language"),
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


async def language_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await require_registered_user(update):
        return

    query = update.callback_query
    await query.answer()
    selected_language = query.data.split(":", 1)[1]

    if selected_language not in ("en", "sl"):
        user_language = await asyncio.to_thread(
            load_user_language, update.effective_user.id
        )
        await query.edit_message_text(translate(user_language, "invalid_selection"))
        return


    await asyncio.to_thread(
        save_user_language, update.effective_user.id, selected_language
    )

    await update_command_menu(
            context.bot,
            update.effective_chat.id,
            selected_language,
        )
    
    await query.edit_message_text(translate(selected_language, "language_saved"))
