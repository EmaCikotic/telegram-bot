from storage.database import get_database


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
        .select("telegram_user_id, chat_id, alert_time, alert_timezone")
        .eq("alerts_enabled", True)
        .execute()
    )

    return result.data


# Check if the user's initial job history has been saved
def is_history_initialized(user_id):
    database = get_database()

    result = (
        database.table("bot_users")
        .select("history_initialized")
        .eq("telegram_user_id", user_id)
        .execute()
    )

    if not result.data:
        raise RuntimeError("User not found.")

    return result.data[0]["history_initialized"]


# Mark the initial history as ready and enable daily alerts.
def complete_subscription_setup(user_id):
    database = get_database()

    result = (
        database.table("bot_users")
        .update(
            {
                "history_initialized": True,
                "alerts_enabled": True,
            }
        )
        .eq("telegram_user_id", user_id)
        .execute()
    )

    if not result.data:
        raise RuntimeError("User not found.")
