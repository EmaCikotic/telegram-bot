import asyncio
import copy
import math

from access import require_registered_user
from job_search import get_selected_searches
from localization.translations import translate
from location_catalogue import REGION_LABELS
from sources.studentski.categories import category_groups
from sources.studentski.locations import location_options
from sources.studentski.scraper import default_filters
from storage.filter_storage import load_database_filters, save_database_filters
from storage.language_storage import load_user_language
from storage.schedule_storage import load_alert_schedule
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

    schedule = await asyncio.to_thread(load_alert_schedule, update.effective_user.id)

    regions = filters["regions"]

    category_names = {}

    for code, group in category_groups.items():
        category_names[code] = group["name"]
        category_names.update(group["children"])

    selected = set(filters["categories"])
    display_names = []

    location_text = (
        ", ".join(REGION_LABELS.get(region, region) for region in regions)
        if regions
        else translate(user_language, "all_locations")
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
        "mojedelo": "MojeDelo",
    }

    active_searches = get_selected_searches(filters)

    source_text = ", ".join(source_labels[source] for source, _ in active_searches)

    if not source_text:
        source_text = translate(user_language, "no_active_sources")

    job_type_text = ", ".join(
        translate(user_language, f"job_type_{job_type}")
        for job_type in filters["job_types"]
    )

    message = translate(user_language, "settings").format(
        job_types=job_type_text,
        alert_time=schedule["alert_time"][:5],
        alert_timezone=schedule["alert_timezone"],
        sources=source_text,
        locations=location_text,
        categories=category_text,
    )

    has_student_search = any(
        source in ("studentski-servis", "mjob")
        for source, _ in get_selected_searches(filters)
    )

    if has_student_search:
        message += "\n" + translate(user_language, "settings_student_pay").format(
            min_pay=filters["min_pay"],
            max_pay=filters["max_pay"],
        )
    await update.message.reply_text(message)


# /minpay update
async def minpay(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await require_registered_user(update):
        return

    user_language = await asyncio.to_thread(
        load_user_language, update.effective_user.id
    )

    if len(context.args) != 1:
        await update.message.reply_text(translate(user_language, "minpay_usage"))
        return

    try:
        min_pay = float(context.args[0])
    except ValueError:
        await update.message.reply_text(translate(user_language, "minpay_number"))
        return

    filters = await asyncio.to_thread(
        load_database_filters,
        update.effective_user.id,
    )

    if min_pay < 0 or min_pay > filters["max_pay"] or not math.isfinite(min_pay):
        await update.message.reply_text(
            translate(user_language, "minpay_invalid").format(
                max_pay=filters["max_pay"]
            )
        )
        return

    # update the min pay
    filters["min_pay"] = min_pay

    await asyncio.to_thread(
        save_database_filters,
        update.effective_user.id,
        filters,
    )

    await update.message.reply_text(
        translate(user_language, "minpay_saved").format(pay=min_pay)
    )


# /maxpay update
async def maxpay(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await require_registered_user(update):
        return

    user_language = await asyncio.to_thread(
        load_user_language, update.effective_user.id
    )

    if len(context.args) != 1:
        await update.message.reply_text(translate(user_language, "maxpay_usage"))
        return

    try:
        max_pay = float(context.args[0])
    except ValueError:
        await update.message.reply_text(translate(user_language, "maxpay_number"))
        return

    filters = await asyncio.to_thread(
        load_database_filters,
        update.effective_user.id,
    )

    if max_pay < 0 or max_pay < filters["min_pay"] or not math.isfinite(max_pay):
        await update.message.reply_text(
            translate(user_language, "maxpay_invalid").format(
                min_pay=filters["min_pay"]
            )
        )
        return

    # update the min pay
    filters["max_pay"] = max_pay

    await asyncio.to_thread(
        save_database_filters,
        update.effective_user.id,
        filters,
    )

    await update.message.reply_text(
        translate(user_language, "maxpay_saved").format(pay=max_pay)
    )


# /location update
async def location(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await require_registered_user(update):
        return

    user_id = update.effective_user.id

    user_language = await asyncio.to_thread(
        load_user_language,
        user_id,
    )

    choices = ", ".join(["all", *REGION_LABELS])

    if len(context.args) != 1:
        await update.effective_message.reply_text(
            translate(user_language, "location_usage").format(choices=choices)
        )
        return

    choice = context.args[0].lower()

    if choice != "all" and choice not in REGION_LABELS:
        await update.effective_message.reply_text(
            translate(user_language, "location_unknown").format(choices=choices)
        )
        return

    filters = await asyncio.to_thread(
        load_database_filters,
        user_id,
    )

    # Store a shared region code
    # Each source converts it separately
    filters["regions"] = [] if choice == "all" else [choice]

    await asyncio.to_thread(
        save_database_filters,
        user_id,
        filters,
    )

    area = (
        translate(user_language, "all_locations")
        if choice == "all"
        else REGION_LABELS[choice]
    )

    await update.effective_message.reply_text(
        translate(user_language, "location_saved").format(area=area)
    )


# /resetfilters
async def resetfilters(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await require_registered_user(update):
        return

    user_language = await asyncio.to_thread(
        load_user_language, update.effective_user.id
    )

    if len(context.args) != 0:
        await update.message.reply_text(translate(user_language, "resetfilters_usage"))
        return

    # get the default filters
    filters = copy.deepcopy(default_filters)

    await asyncio.to_thread(
        save_database_filters,
        update.effective_user.id,
        filters,
    )

    await update.message.reply_text(translate(user_language, "resetfilters_saved"))
