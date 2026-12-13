import asyncio

from access import require_registered_user
from localization.translations import translate
from storage.database import get_database
from storage.language_storage import load_user_language
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import ContextTypes

JOB_TYPE_CHOICES = {
    "student": ["student"],
    "regular": ["regular"],
    "both": ["student", "regular"],
}


def save_job_types(user_id, job_types):
    if job_types not in JOB_TYPE_CHOICES.values():
        raise ValueError("Invalid job-type selection.")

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
            InlineKeyboardButton(
                text=translate(user_language, "job_type_student"),
                callback_data="jobtype:student",
            )
        ],
        [
            InlineKeyboardButton(
                text=translate(user_language, "job_type_regular"),
                callback_data="jobtype:regular",
            )
        ],
        [
            InlineKeyboardButton(
                text=translate(user_language, "job_types_both"),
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
    selected_types = JOB_TYPE_CHOICES.get(choice)

    if selected_types is None:
        await query.answer(
            translate(user_language, "invalid_selection"),
            show_alert=True,
        )
        return

    await query.answer()

    await asyncio.to_thread(
        save_job_types,
        update.effective_user.id,
        selected_types,
    )

    labels = [
        translate(user_language, f"job_type_{job_type}") for job_type in selected_types
    ]

    await query.edit_message_text(
        translate(user_language, "job_types_saved").format(job_types=", ".join(labels))
    )
