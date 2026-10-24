import copy

from storage.database import get_database
from sources.studentski.scraper import default_filters

# Register a Telegram user in Supabase and create their default filters.
# Existing users keep their saved settings and subscription status.


def register_user(user_id, chat_id):
    database = get_database()

    (
        database.table("bot_users")
        .upsert(
            {
                "telegram_user_id": user_id,
                "chat_id": chat_id,
            },
            on_conflict="telegram_user_id",
            ignore_duplicates=True,
        )
        .execute()
    )

    filters = copy.deepcopy(default_filters)

    (
        database.table("user_filters")
        .upsert(
            {
                "telegram_user_id": user_id,
                "categories": filters["categories"],
                "regions": filters["regions"],
                "min_pay": filters["min_pay"],
                "max_pay": filters["max_pay"],
            },
            on_conflict="telegram_user_id",
            ignore_duplicates=True,
        )
        .execute()
    )
