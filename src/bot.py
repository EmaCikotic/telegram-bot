import asyncio
import logging
import os
from datetime import datetime, timezone
from pathlib import Path

from access import require_registered_user
from dotenv import load_dotenv
from handlers.category_handlers import (
    categories,
    category_actions,
    category_callback,
    select_category,
)
from handlers.command_menu import update_command_menu
from handlers.filter_handlers import location, maxpay, minpay, resetfilters, settings
from handlers.job_type_handlers import jobtype, jobtype_callback
from handlers.language_handlers import language, language_callback
from handlers.schedule_handlers import alerttime
from handlers.source_handlers import source_callback, sources
from job_search import search_job_sources, search_mjob, search_studentski_servis
from localization.translations import translate
from scheduling import get_due_alert_date
from storage.filter_storage import load_database_filters
from storage.history_storage import (
    initialize_source_history,
    is_source_initialized,
    load_seen_job_ids,
    save_sent_job,
)
from storage.language_storage import load_user_language
from storage.schedule_storage import claim_daily_alert, complete_daily_alert
from storage.subscription_storage import load_active_subscriptions, set_alerts_enabled
from storage.user_storage import register_user
from telegram import Update
from telegram.error import TelegramError
from telegram.ext import (
    Application,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
)
from storage.schedule_storage import claim_daily_warning

logger = logging.getLogger(__name__)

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
def format_job(advert, user_language="en"):
    source_names = {
        "mjob": "Mjob",
        "studentski-servis": "e-Študentski Servis",
        # more will be added
    }
    source = source_names.get(
        advert.get("source", "studentski-servis"),
        translate(user_language, "unknown_source"),
    )

    return translate(user_language, "job_listing").format(
        source=source,
        title=advert["title"],
        company=advert["company"],
        location=advert["location"],
        pay=advert["pay"],
        link=advert["link"],
    )


# def save_state(state):
#    state_text = json.dumps(state, indent=2)
#    STATE_FILE.write_text(state_text, encoding="utf-8")


# /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_chat.type != "private":
        user_language = await asyncio.to_thread(
            load_user_language, update.effective_user.id
        )

        await update.effective_message.reply_text(
            translate(user_language, "private_chat_required")
        )
        return

    await asyncio.to_thread(
        register_user,
        update.effective_user.id,
        update.effective_chat.id,
    )

    user_language = await asyncio.to_thread(
        load_user_language,
        update.effective_user.id,
    )

    await update_command_menu(
        context.bot,
        update.effective_chat.id,
        user_language,
    )
    await update.effective_message.reply_text(translate(user_language, "welcome"))


# /jobs
async def jobs(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await require_registered_user(update):
        return

    user_language = await asyncio.to_thread(
        load_user_language, update.effective_user.id
    )

    await update.message.reply_text(translate(user_language, "jobs_searching"))

    filters = await asyncio.to_thread(
        load_database_filters,
        update.effective_user.id,
    )

    ads, warnings = await search_job_sources(filters)

    for warning in warnings:
        await update.message.reply_text(
            translate(user_language, warning["key"]).format(**warning["values"])
        )

    await update.message.reply_text(
        translate(user_language, "jobs_found").format(count=len(ads))
    )

    for advert in ads:
        await update.message.reply_text(format_job(advert, user_language))


# /subscribe - for scheduling
async def subscribe(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await require_registered_user(update):
        return

    user_id = update.effective_user.id
    user_language = "en"

    try:
        user_language = await asyncio.to_thread(load_user_language, user_id)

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
                translate(user_language, "subscription_preparing").format(source=source)
            )

            adverts = await asyncio.to_thread(search_functions[source], filters)

            await asyncio.to_thread(
                initialize_source_history,
                user_id,
                source,
                adverts,
            )

        await asyncio.to_thread(set_alerts_enabled, user_id, True)

    except Exception:
        logger.exception("Subscription setup failed for user %s", user_id)
        await update.effective_message.reply_text(
            translate(user_language, "subscription_failed")
        )
        return

    await update.effective_message.reply_text(
        translate(user_language, "subscription_enabled")
    )


# unsubscribe
async def unsubscribe(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await require_registered_user(update):
        return

    user_language = await asyncio.to_thread(
        load_user_language, update.effective_user.id
    )

    await asyncio.to_thread(
        set_alerts_enabled,
        update.effective_user.id,
        False,
    )

    await update.message.reply_text(translate(user_language, "subscription_disabled"))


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
            due_date = get_due_alert_date(
                subscription,
                datetime.now(timezone.utc),
            )

            if due_date is None:
                continue

            claim_token = await asyncio.to_thread(
                claim_daily_alert,
                user_id,
                due_date,
            )

            if not claim_token:
                continue

            success = await send_jobs_to_user(
                bot,
                user_id,
                subscription["chat_id"],
                due_date,
                claim_token,
            )

            if success:
                await asyncio.to_thread(
                    complete_daily_alert,
                    user_id,
                    due_date,
                    claim_token,
                )

        except Exception:
            logger.exception("Scheduled alerts failed for user %s", user_id)


async def send_jobs_to_user(bot, user_id, chat_id, alert_date, claim_token):

    filters = await asyncio.to_thread(load_database_filters, user_id)
    user_language = await asyncio.to_thread(load_user_language, user_id)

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

            seen_ids = await asyncio.to_thread(load_seen_job_ids, user_id, source)

            for advert in adverts:
                job_id = advert["source_job_id"]

                if job_id in seen_ids:
                    continue

                unseen_count += 1

                try:
                    await bot.send_message(
                        chat_id=chat_id,
                        text=format_job(advert, user_language),
                    )
                except TelegramError:
                    had_problem = True
                    logger.exception(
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
            logger.exception("%s alerts failed for user %s", source, user_id)

    if baseline_created:
        await bot.send_message(
            chat_id=chat_id,
            text=translate(user_language, "alerts_history_ready"),
        )
        
    if had_problem:
        should_warn = await asyncio.to_thread(
            claim_daily_warning, user_id, alert_date, claim_token
        )
        if should_warn:
            await bot.send_message(
                chat_id=chat_id,
                text=translate(user_language, "alerts_problem"),
            )
    elif unseen_count == 0 and not baseline_created:
        await bot.send_message(
            chat_id=chat_id,
            text=translate(user_language, "alerts_no_new"),
        )

    return not had_problem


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
    app.add_handler(CommandHandler("source", sources))
    app.add_handler(
        CallbackQueryHandler(
            source_callback,
            pattern=r"^sources:(both|studentski-servis|mjob)$",
        )
    )
    app.add_handler(CommandHandler("language", language))
    app.add_handler(
        CallbackQueryHandler(
            language_callback,
            pattern=r"^language:(en|sl)$",
        )
    )
    app.add_handler(
        CallbackQueryHandler(
            category_actions,
            pattern=r"^category_(save|cancel)$",
        )
    )
    app.add_handler(CommandHandler("jobtype", jobtype))
    app.add_handler(
        CallbackQueryHandler(
            jobtype_callback,
            pattern=r"^jobtype:(student|regular|both)$",
        )
    )
    app.add_handler(CommandHandler("alerttime", alerttime))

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
