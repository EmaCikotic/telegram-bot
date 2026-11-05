from datetime import datetime, timezone

from storage.database import get_database


def load_alert_schedule(user_id):
    database = get_database()

    result = (
        database.table("bot_users")
        .select("alert_time, alert_timezone")
        .eq("telegram_user_id", user_id)
        .execute()
    )
    if not result.data:
        raise RuntimeError("User not found.")

    return result.data[0]


def save_alert_time(user_id, alert_time):
    database = get_database()

    result = (
        database.table("bot_users")
        .update({"alert_time": alert_time})
        .eq("telegram_user_id", user_id)
        .execute()
    )

    if not result.data:
        raise RuntimeError("User not found.")

    return result.data[0]


def claim_daily_alert(user_id, alert_date):
    database = get_database()

    result = database.rpc(  # call the function from db
        "claim_daily_alert",
        {
            "p_user_id": user_id,
            "p_alert_date": alert_date.isoformat(),
        },
    ).execute()

    return result.data


def complete_daily_alert(user_id, alert_date, claim_token):
    database = get_database()

    result = (
        database.table("daily_alert_runs")
        .update(
            {
                "status": "completed",
                "completed_at": datetime.now(timezone.utc).isoformat(),
            }
        )
        .eq("telegram_user_id", user_id)
        .eq("alert_date", alert_date.isoformat())
        .eq("claim_token", claim_token)
        .eq("status", "running")
        .execute()
    )

    if not result.data:
        raise RuntimeError("The daily-check reservation is no longer valid.")


def claim_daily_warning(user_id, alert_date, claim_token):
    database = get_database()

    result = (
        database.table("daily_alert_runs")
        .update({"warning_claimed": True})
        .eq("telegram_user_id", user_id)
        .eq("alert_date", alert_date.isoformat())
        .eq("claim_token", claim_token)
        .eq("status", "running")
        .eq("warning_claimed", False)
        .execute()
    )

    return bool(result.data)
