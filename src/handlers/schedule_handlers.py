import asyncio

from access import require_registered_user
from localization.translations import translate
from storage.language_storage import load_user_language
from storage.schedule_storage import load_alert_schedule, save_alert_time
from telegram import Update
from telegram.ext import ContextTypes


def parse_alert_time(value):
    # split the input
    parts = value.split(":")

    if len(parts) not in (1, 2):
        raise ValueError("Use H or H::MM")

    # convert to numbers
    hour = int(parts[0])
    minute = int(parts[1]) if len(parts) == 2 else 0

    if not 0 <= hour <= 23:
        raise ValueError("Hour must be between 0 and 23.")

    if not 0 <= minute <= 59:
        raise ValueError("Minute must be between 0 and 59.")

    return f"{hour:02d}:{minute:02d}:00"


async def alerttime(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await require_registered_user(update):
        return

    user_id = update.effective_user.id

    user_language = await asyncio.to_thread(
        load_user_language, update.effective_user.id
    )

    schedule = await asyncio.to_thread(load_alert_schedule, user_id)

    if not context.args:
        await update.effective_message.reply_text(
            translate(user_language, "alerttime_current").format(
                time=schedule["alert_time"][:5],
                timezone=schedule["alert_timezone"],
            )
        )
        return

    if len(context.args) != 1:
        await update.effective_message.reply_text(
            translate(user_language, "alerttime_invalid")
        )
        return

    try:
        alert_time = parse_alert_time(context.args[0])
    except ValueError:
        await update.effective_message.reply_text(
            translate(user_language, "alerttime_invalid")
        )
        return
    await asyncio.to_thread(save_alert_time, user_id, alert_time)

    await update.effective_message.reply_text(
            translate(user_language, "alerttime_saved").format(
                time=alert_time[:5],
                timezone=schedule["alert_timezone"],
            )
        )
