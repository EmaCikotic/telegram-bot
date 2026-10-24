import asyncio

from access import require_registered_user
from storage.database import get_database
from storage.filter_storage import load_database_filters
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import ContextTypes

SOURCE_CHOICES = {
    "both": ["studentski-servis", "mjob"],
    "studentski-servis": ["studentski-servis"],
    "mjob": ["mjob"],
}


def save_sources(user_id, selected_sources):
    database = get_database()

    result = (
        database.table("user_filters")
        .update({"sources": selected_sources})
        .eq("telegram_user_id", user_id)
        .execute()
    )

    if not result.data:
        raise RuntimeError("User filters not found.")


# /sources command
async def sources(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await require_registered_user(update):
        return

    filters = await asyncio.to_thread(load_database_filters, update.effective_user.id)

    # buttons
    keyboard = [
        [
            InlineKeyboardButton(
                text="Both sources",
                callback_data="sources:both",
            )
        ],
        [
            InlineKeyboardButton(
                text="e-Študentski Servis only",
                callback_data="sources:studentski-servis",
            )
        ],
        [
            InlineKeyboardButton(
                text="Mjob only",
                callback_data="sources:mjob",
            )
        ],
    ]

    await update.effective_message.reply_text(
        "Choose your job sources:",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


async def source_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await require_registered_user(update):
        return

    query = update.callback_query
    choice = query.data.split(":", 1)[1]
    selected_sources = SOURCE_CHOICES.get(choice)

    if selected_sources is None:
        await query.answer("Invalid selection.", show_alert=True)
        return

    await query.answer()

    await asyncio.to_thread(
        save_sources,
        update.effective_user.id,
        selected_sources,
    )

    await query.edit_message_text(f"Saved sources: {', '.join(selected_sources)}")
