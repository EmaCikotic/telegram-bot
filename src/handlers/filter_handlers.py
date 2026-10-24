import asyncio
import copy
import math

from access import require_registered_user
from localization.translations import translate
from sources.studentski.categories import category_groups
from sources.studentski.locations import location_options
from sources.studentski.scraper import default_filters
from storage.filter_storage import load_database_filters, save_database_filters
from storage.language_storage import load_user_language
from telegram import Update
from telegram.ext import ContextTypes


# /settings
async def settings(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await require_registered_user(update):
        return

    filters = await asyncio.to_thread(
        load_database_filters,
        update.effective_user.id,
    )

    user_language = await asyncio.to_thread(
        load_user_language, update.effective_user.id
    )

    regions = filters["regions"]

    category_names = {}

    for code, group in category_groups.items():
        category_names[code] = group["name"]
        category_names.update(group["children"])

    selected = set(filters["categories"])
    display_names = []

    location_text = (
        ", ".join(regions) if regions else translate(user_language, "all_locations")
    )

    for code in filters["categories"]:
        # Hide child names when their whole group is selected
        if any(
            code in group["children"] and parent_code in selected
            for parent_code, group in category_groups.items()
        ):
            continue

        display_names.append(category_names.get(code, code))

    category_text = (
        ", ".join(display_names)
        if display_names
        else translate(user_language, "all_categories")
    )

    source_labels = {
        "studentski-servis": "e-Študentski Servis",
        "mjob": "Mjob",
    }

    source_text = ", ".join(source_labels[source] for source in filters["sources"])

    message = translate(user_language, "settings").format(
        sources=source_text,
        locations=location_text,
        categories=category_text,
        min_pay=filters["min_pay"],
        max_pay=filters["max_pay"],
    )
    await update.message.reply_text(message)


# /minpay update
async def minpay(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await require_registered_user(update):
        return

    if len(context.args) != 1:
        await update.message.reply_text("Usage: /minpay 10")
        return

    try:
        min_pay = float(context.args[0])
    except ValueError:
        await update.message.reply_text("Enter a number, for example: /minpay 10")
        return

    filters = await asyncio.to_thread(
        load_database_filters,
        update.effective_user.id,
    )

    if min_pay < 0 or min_pay > filters["max_pay"] or not math.isfinite(min_pay):
        await update.message.reply_text(
            f"The minmum hourly wage has to be a finite number between zero and the current maximum:{filters['max_pay']}"
        )
        return

    # update the min pay
    filters["min_pay"] = min_pay

    await asyncio.to_thread(
        save_database_filters,
        update.effective_user.id,
        filters,
    )

    await update.message.reply_text(f"Minimum pay set to €{min_pay:g}/hour (net).")


# /maxpay update
async def maxpay(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await require_registered_user(update):
        return

    if len(context.args) != 1:
        await update.message.reply_text("Usage: /maxpay 20")
        return

    try:
        max_pay = float(context.args[0])
    except ValueError:
        await update.message.reply_text("Enter a number, for example: /maxpay 100")
        return

    filters = await asyncio.to_thread(
        load_database_filters,
        update.effective_user.id,
    )

    if max_pay < 0 or max_pay < filters["min_pay"] or not math.isfinite(max_pay):
        await update.message.reply_text(
            f"The maximum must be finite and at least the current minimum: {filters['min_pay']}"
        )
        return

    # update the min pay
    filters["max_pay"] = max_pay

    await asyncio.to_thread(
        save_database_filters,
        update.effective_user.id,
        filters,
    )

    await update.message.reply_text(f"Maximal pay set to €{max_pay:g}/hour (net).")


# /location update
async def location(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await require_registered_user(update):
        return

    choices = ", ".join(location_options)

    if len(context.args) != 1:
        await update.message.reply_text(
            f"Usage: /location <area>\nAvailable: {choices}"
        )
        return

    choice = context.args[0].lower()

    if choice not in location_options:
        await update.message.reply_text(f"Unknown location.\nAvailable: {choices}")
        return

    filters = await asyncio.to_thread(
        load_database_filters,
        update.effective_user.id,
    )
    filters["regions"] = location_options[choice].copy()

    await asyncio.to_thread(
        save_database_filters,
        update.effective_user.id,
        filters,
    )

    await update.message.reply_text(f"Location set to: {choice}. Use /jobs to search.")


# /resetfilters
async def resetfilters(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await require_registered_user(update):
        return

    if len(context.args) != 0:
        await update.message.reply_text("Usage: /resetfilters")
        return

    # get the default filters
    filters = copy.deepcopy(default_filters)

    await asyncio.to_thread(
        save_database_filters,
        update.effective_user.id,
        filters,
    )

    await update.message.reply_text(
        "Filters reset to default. Use /settings to view them "
    )
