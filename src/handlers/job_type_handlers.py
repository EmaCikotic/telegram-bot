import asyncio

from access import require_registered_user
from localization.translations import translate
from storage.database import get_database
from storage.language_storage import load_user_language
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import ContextTypes


def save_job_types(user_id, job_types):
    # Only student jobs are available for now.
    if job_types != ["student"]:
        raise ValueError("Regular-job sources are not available yet.")

    result = (
        get_database()
        .table("user_filters")
        .update({"job_types": job_types})
        .eq("telegram_user_id", user_id)
        .execute()
    )

    if not result.data:
        raise RuntimeError("User filters not found.")


async def jobtype(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await require_registered_user(update):
        return

    user_language = await asyncio.to_thread(
        load_user_language, update.effective_user.id
    )

    keyboard = [
        [
            InlineKeyboardButton(  # student jobs
                text=translate(user_language, "job_type_student"),
                callback_data="jobtype:student",
            )
        ],
        [
            InlineKeyboardButton(  # regular jobs
                text=translate(user_language, "job_types_coming_soon").format(
                    label=translate(user_language, "job_type_regular")
                ),
                callback_data="jobtype:regular",
            )
        ],
        [
            InlineKeyboardButton(  # both
                text=translate(user_language, "job_types_coming_soon").format(
                    label=translate(user_language, "job_types_both")
                ),
                callback_data="jobtype:both",
            )
        ],
    ]

    await update.effective_message.reply_text(
        translate(user_language, "job_types_choose"),
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


async def jobtype_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await require_registered_user(update):
        return

    query = update.callback_query
    user_language = await asyncio.to_thread(
        load_user_language, update.effective_user.id
    )
    choice = query.data.split(":", 1)[1]

    if choice in ("regular", "both"):
        await query.answer(
            translate(user_language, "job_types_unavailable"),
            show_alert=True,
        )
        return

    if choice != "student":
        await query.answer(
            translate(user_language, "invalid_selection"),
            show_alert=True,
        )
        return

    await query.answer()

    await asyncio.to_thread(
        save_job_types,
        update.effective_user.id,
        ["student"],
    )

    await query.edit_message_text(
        translate(user_language, "job_types_saved").format(
            job_types=translate(user_language, "job_type_student")
        )
    )
