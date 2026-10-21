import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import (
    Application,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
)
from scraper import fetch_student_jobs, default_filters, build_search_url
import asyncio
import requests
from pathlib import Path
from telegram.error import TelegramError
from categories import category_groups
from access import require_registered_user
from filter_storage import load_database_filters
from category_handlers import categories, category_callback, select_category
from locations import location_options
from filter_handlers import settings, minpay, maxpay, location, resetfilters
from subscription_storage import set_alerts_enabled
from history_storage import load_seen_job_ids, save_sent_job
from subscription_storage import load_active_subscriptions
from urllib.parse import urlsplit, parse_qs
from user_storage import register_user
from subscription_storage import (
    is_history_initialized,
    complete_subscription_setup,
)
from history_storage import save_initial_history
import logging
from job_search import search_job_sources
from job_search import search_studentski_servis, search_mjob
from history_storage import initialize_source_history, is_source_initialized
from source_handlers import sources, source_callback

PROJECT_ROOT = Path(__file__).resolve().parent.parent  # finds the folder
# STATE_FILE = (
#    PROJECT_ROOT / "data" / "subscriptions.json"
# )  # points to the json file inside data


# STATE_FILE.parent.mkdir(parents=True, exist_ok=True)


load_dotenv()

token = os.getenv("TELEGRAM_BOT_TOKEN")

if token:
    print("sucessfully read")
else:
    raise SystemExit("Missing TELEGRAM_BOT_TOKEN. Add it to your .env file.")


# helper function
def format_job(advert):
    source_names = {
        "mjob": "Mjob",
        "studentski-servis": "e-Študentski Servis",
        # more will be added
    }
    source = source_names.get(
        advert.get("source", "studentski-servis"),
        "Unknown source",
    )

    return (
        f"Source: {source}\n"
        f"Title: {advert['title']}\n"
        f"Company: {advert['company']}\n"
        f"Location: {advert['location']}\n"
        f"Pay: {advert['pay']}\n"
        f"Link: {advert['link']}"
    )


# def save_state(state):
#    state_text = json.dumps(state, indent=2)
#    STATE_FILE.write_text(state_text, encoding="utf-8")


# /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_chat.type != "private":
        await update.effective_message.reply_text(
            "Please message me in a private chat to use the bot."
        )
        return

    await asyncio.to_thread(
        register_user,
        update.effective_user.id,
        update.effective_chat.id,
    )

    await update.effective_message.reply_text(
        "Welcome! Use /settings to view your filters, "
        "/jobs to find jobs, and /subscribe to enable daily alerts."
    )


# /jobs
async def jobs(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await require_registered_user(update):
        return

    await update.message.reply_text("Looking for jobs on both sources...")

    filters = await asyncio.to_thread(
        load_database_filters,
        update.effective_user.id,
    )

    ads, warnings = await search_job_sources(filters)

    for warning in warnings:
        await update.message.reply_text(warning)

    await update.message.reply_text(f"Found {len(ads)} matching listings.")

    for advert in ads:
        await update.message.reply_text(format_job(advert))


# /subscribe - for scheduling
async def subscribe(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await require_registered_user(update):
        return

    user_id = update.effective_user.id

    try:
        filters = await asyncio.to_thread(load_database_filters, user_id)

        selected_sources = filters.get("sources", ["studentski-servis", "mjob"])

        search_functions = {
            "studentski-servis": search_studentski_servis,
            "mjob": search_mjob,
        }

        for source in selected_sources:
            initialized = await asyncio.to_thread(
                is_source_initialized, user_id, source
            )

            if initialized:
                continue

            await update.effective_message.reply_text(
                f"Preparing history for {source}..."
            )

            adverts = await asyncio.to_thread(search_functions[source], filters)

            await asyncio.to_thread(
                initialize_source_history,
                user_id,
                source,
                adverts,
            )

        # Enable alerts after all selected sources are ready
        await asyncio.to_thread(set_alerts_enabled, user_id, True)

    except Exception:
        logging.exception("Subscription setup failed for user %s", user_id)
        await update.effective_message.reply_text(
            "Could not complete subscription setup. Please try /subscribe again later."
        )
        return

    await update.effective_message.reply_text("Daily alerts enabled.")


# unsubscribe
async def unsubscribe(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await require_registered_user(update):
        return

    await asyncio.to_thread(
        set_alerts_enabled,
        update.effective_user.id,
        False,
    )

    await update.message.reply_text("Subscription disabled in the database.")


# def load_state():
#    if not STATE_FILE.exists():
#        return {}
#    else:
#        state_text = STATE_FILE.read_text(encoding="utf-8")

#       try:           state = json.loads(state_text)  # turn into dictionary
#        except json.JSONDecodeError:
#            raise RuntimeError(
#                "Subscription file contains invalid JSON. Fix it before continuing"
#            )
#
#   return state


async def send_new_jobs(bot):
    subscriptions = await asyncio.to_thread(load_active_subscriptions)

    for subscription in subscriptions:
        user_id = subscription["telegram_user_id"]

        try:
            await send_jobs_to_user(
                bot,
                user_id,
                subscription["chat_id"],
            )
        except Exception:
            logging.exception("Daily alerts failed for user %s", user_id)


async def send_jobs_to_user(bot, user_id, chat_id):
    filters = await asyncio.to_thread(load_database_filters, user_id)

    selected_sources = filters.get("sources", ["studentski-servis", "mjob"])

    sources = []

    if "studentski-servis" in selected_sources:
        sources.append(("studentski-servis", search_studentski_servis))

    if "mjob" in selected_sources:
        sources.append(("mjob", search_mjob))

    unseen_count = 0
    had_problem = False
    baseline_created = False

    for source, search in sources:
        try:
            adverts = await asyncio.to_thread(search, filters)

            # initialization applies to either source
            initialized_now = await asyncio.to_thread(
                initialize_source_history,
                user_id,
                source,
                adverts,
            )

            if initialized_now:
                baseline_created = True
                continue

                if initialized_now:
                    baseline_created = True
                    continue

            seen_ids = await asyncio.to_thread(load_seen_job_ids, user_id, source)

            for advert in adverts:
                job_id = advert["source_job_id"]

                if job_id in seen_ids:
                    continue

                unseen_count += 1

                try:
                    await bot.send_message(
                        chat_id=chat_id,
                        text=format_job(advert),
                    )
                except TelegramError:
                    had_problem = True
                    logging.exception(
                        "Could not send %s job %s to user %s",
                        source,
                        job_id,
                        user_id,
                    )
                    continue

                # Record history only after Telegram accepts the message.
                await asyncio.to_thread(
                    save_sent_job,
                    user_id,
                    source,
                    job_id,
                    advert["link"],
                )
                seen_ids.add(job_id)

        except Exception:
            had_problem = True
            logging.exception("%s alerts failed for user %s", source, user_id)

    if baseline_created:
        await bot.send_message(
            chat_id=chat_id,
            text=(
                "History prepared for newly enabled sources. "
                "Future checks will send newly found listings."
            ),
        )

    if had_problem:
        await bot.send_message(
            chat_id=chat_id,
            text="Some listings could not be checked or sent. Please try again later.",
        )
    elif unseen_count == 0 and not baseline_created:
        await bot.send_message(
            chat_id=chat_id,
            text="Daily check complete: no new jobs found.",
        )


async def send_daily_jobs(context: ContextTypes.DEFAULT_TYPE):
    await send_new_jobs(context.bot)


def main():

    app = Application.builder().token(token).build()

    # commands for the bot

    # basic commands
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("jobs", jobs))
    app.add_handler(CommandHandler("subscribe", subscribe))
    app.add_handler(CommandHandler("unsubscribe", unsubscribe))

    # filtering
    app.add_handler(CommandHandler("settings", settings))
    app.add_handler(CommandHandler("minpay", minpay))
    app.add_handler(CommandHandler("maxpay", maxpay))
    app.add_handler(CommandHandler("resetfilters", resetfilters))
    app.add_handler(CommandHandler("location", location))
    app.add_handler(CommandHandler("categories", categories))
    app.add_handler(
        CallbackQueryHandler(
            category_callback,
            pattern=r"^(category:\d+|category_back)$",
        )
    )
    app.add_handler(
        CallbackQueryHandler(
            select_category,
            pattern=r"^select_category:\d+(?::A\d+)?$",
        )
    )
    app.add_handler(CommandHandler("sources", sources))
    app.add_handler(
        CallbackQueryHandler(
            source_callback,
            pattern=r"^sources:(both|studentski-servis|mjob)$",
        )
    )

    # send daily
    # app.job_queue.run_daily(
    #    callback=send_daily_jobs,
    #    time=time(hour=12, minute=0, tzinfo=ZoneInfo("Europe/Ljubljana")),
    # )

    # test
    # app.job_queue.run_once(send_daily_jobs, when=10)

    webhook_url = os.getenv("RENDER_EXTERNAL_URL") or os.getenv("WEBHOOK_URL")

    if webhook_url:
        webhook_secret = os.getenv("WEBHOOK_SECRET")

        if not webhook_secret:
            raise SystemExit("Missing WEBHOOK_SECRET.")

        app.run_webhook(
            listen="0.0.0.0",
            port=int(os.getenv("PORT", "10000")),
            url_path="telegram",
            webhook_url=f"{webhook_url.rstrip('/')}/telegram",
            secret_token=webhook_secret,
        )
    else:
        print("Bot is listening. Send /start in Telegram.")
        app.run_polling()


if __name__ == "__main__":
    main()
