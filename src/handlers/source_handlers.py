import asyncio

from access import require_registered_user
from localization.translations import translate
from storage.database import get_database
from storage.filter_storage import load_database_filters
from storage.language_storage import load_user_language
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import ContextTypes

SOURCE_CHOICES = {
    "both": ["studentski-servis", "mjob"],
    "studentski-servis": ["studentski-servis"],
    "mjob": ["mjob"],
    "mojedelo": ["mojedelo"],
    "all": ["studentski-servis", "mjob", "mojedelo"],
}

SOURCE_LABELS = {
    "studentski-servis": "e-Študentski Servis",
    "mjob": "Mjob",
    "mojedelo": "MojeDelo",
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

    user_id = update.effective_user.id

    user_language = await asyncio.to_thread(load_user_language, user_id)
    filters = await asyncio.to_thread(load_database_filters, user_id)

    current = ", ".join(SOURCE_LABELS[source] for source in filters["sources"])

    keyboard = [
        [
            InlineKeyboardButton(
                text=translate(user_language, "sources_both"),
                callback_data="sources:both",
            )
        ],
        [
            InlineKeyboardButton(
                text=translate(user_language, "sources_only").format(
                    source="e-Študentski Servis"
                ),
                callback_data="sources:studentski-servis",
            )
        ],
        [
            InlineKeyboardButton(
                text=translate(user_language, "sources_only").format(source="Mjob"),
                callback_data="sources:mjob",
            )
        ],
        [
            InlineKeyboardButton(
                text=translate(user_language, "sources_only").format(source="MojeDelo"),
                callback_data="sources:mojedelo",
            )
        ],
        [
            InlineKeyboardButton(
                text=translate(user_language, "sources_all"),
                callback_data="sources:all",
            )
        ],
    ]

    await update.effective_message.reply_text(
        translate(user_language, "sources_choose").format(sources=current),
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


async def source_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await require_registered_user(update):
        return

    query = update.callback_query
    await query.answer()

    user_language = await asyncio.to_thread(
        load_user_language, update.effective_user.id
    )

    choice = query.data.split(":", 1)[1]
    selected_sources = SOURCE_CHOICES.get(choice)

    if selected_sources is None:
        await query.edit_message_text(translate(user_language, "invalid_selection"))
        return

    await asyncio.to_thread(
        save_sources,
        update.effective_user.id,
        selected_sources,
    )

    selected = ", ".join(SOURCE_LABELS[source] for source in selected_sources)

    await query.edit_message_text(
        translate(user_language, "sources_saved").format(sources=selected)
    )
