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
