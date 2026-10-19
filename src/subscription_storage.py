from database import get_database


def set_alerts_enabled(user_id, enabled):
    database = get_database()

    result = (
        database.table("bot_users")
        .update({"alerts_enabled": enabled})
        .eq("telegram_user_id", user_id)
        .execute()
    )

    if not result.data:
        raise RuntimeError("User not found.")

    return result.data[0]


def load_active_subscriptions():
    database = get_database()

    result = (
        database.table("bot_users")
        .select("telegram_user_id, chat_id")
        .eq("alerts_enabled", True)
        .execute()
    )

    return result.data
