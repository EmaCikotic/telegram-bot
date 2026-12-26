import asyncio
import json
import os
from pathlib import Path

from storage.database import get_database
from telegram import Bot
from telegram.error import TelegramError

ANNOUNCEMENT_ID = "help-and-shared-regions"
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DELIVERY_FILE = PROJECT_ROOT / "data" / "announcement-history.json"

MESSAGES = {
    "en": (
        "Hey! A couple of updates 🙂\n\n"
        "You can now use /help for instructions on filters, "
        "job sources and daily alerts.\n\n"
        "I also updated /location with 12 Slovenian regions "
        "shared across all three job sites. Your saved location "
        "hasn’t changed — use /location if you’d like to pick a new one."
    ),
    "sl": (
        "Hej! Dve novosti 🙂\n\n"
        "Z ukazom /help zdaj najdeš navodila za filtre, "
        "vire oglasov in dnevna obvestila.\n\n"
        "Posodobila sem tudi /location: zdaj lahko izbiraš med "
        "12 slovenskimi regijami za vse tri vire. Tvoja shranjena "
        "lokacija ostaja enaka — če jo želiš spremeniti, odpri /location."
    ),
}


def load_announcement_users():
    database = get_database()

    result = (
        database.table("bot_users")
        .select("telegram_user_id, chat_id, language")
        .execute()
    )
    return result.data


def get_announcement_message(language):
    return MESSAGES.get(language, MESSAGES["en"])


async def send_test_announcements():
    users = await asyncio.to_thread(load_announcement_users)

    owner_id = os.getenv("OWNER_USER_ID")
    token = os.getenv("TELEGRAM_BOT_TOKEN")

    if not owner_id or not token:
        raise SystemExit("OWNER_USER_ID or TELEGRAM_BOT_TOKEN is missing.")

    owner = None

    for user in users:
        if user["telegram_user_id"] == int(owner_id):
            owner = user
            break

    if owner is None:
        raise SystemExit("Owner not registered")

    async with Bot(token=token) as bot:
        await bot.send_message(
            chat_id=owner["chat_id"],
            text=get_announcement_message(owner["language"]),
        )

    print("Test announcement sent to your account.")


def load_delivered_users():
    if not DELIVERY_FILE.exists():
        return set()

    history_text = DELIVERY_FILE.read_text(encoding="utf-8")
    history = json.loads(history_text)

    return set(history.get(ANNOUNCEMENT_ID, []))


def mark_announcement_delivered(user_id):
    if DELIVERY_FILE.exists():
        history = json.loads(DELIVERY_FILE.read_text(encoding="utf-8"))
    else:
        history = {}

    delivered = set(history.get(ANNOUNCEMENT_ID, []))
    delivered.add(str(user_id))

    history[ANNOUNCEMENT_ID] = sorted(delivered)

    DELIVERY_FILE.parent.mkdir(parents=True, exist_ok=True)

    temporary_file = DELIVERY_FILE.with_suffix(".tmp")
    temporary_file.write_text(
        json.dumps(history, indent=2),
        encoding="utf-8",
    )
    temporary_file.replace(DELIVERY_FILE)


# the broadcast function
async def send_announcement_to_users():
    users = await asyncio.to_thread(load_announcement_users)
    delivered = load_delivered_users()

    pending_users = [
        user for user in users if str(user["telegram_user_id"]) not in delivered
    ]

    print("Users still to notify:", len(pending_users))

    token = os.getenv("TELEGRAM_BOT_TOKEN")

    if not token:
        raise SystemExit("TELEGRAM_BOT_TOKEN is missing.")

    async with Bot(token=token) as bot:
        for user in pending_users:
            try:
                await bot.send_message(
                    chat_id=user["chat_id"],
                    text=get_announcement_message(user["language"]),
                )
            except TelegramError as error:
                print(f"Delivery failed: {type(error).__name__}")
                continue

            mark_announcement_delivered(user["telegram_user_id"])
            print("Delivery recorded.")

            await asyncio.sleep(0.2)


if __name__ == "__main__":
    # test:
    # Push-Location .\src
    # python -m scripts.announce_update
    # Pop-Location
    # asyncio.run(send_test_announcements())

    # send to users:
    # Push-Location .\src
    # python -m scripts.announce_update
    # Pop-Location
    asyncio.run(send_announcement_to_users())
