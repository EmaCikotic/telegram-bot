from storage.database import get_database

database = get_database()


def load_user_language(user_id):

    result = (
        database.table("bot_users")
        .select("language")
        .eq("telegram_user_id", user_id)
        .execute()
    )

    return result.data[0]["language"] if result.data else "en"


def save_user_language(user_id, language):
    if language not in ("en", "sl"):
        raise ValueError("Incorrect language requested")

    result = (
        database.table("bot_users")
        .update({"language": language})
        .eq("telegram_user_id", user_id)
        .execute()
    )

    if not result.data:
        raise RuntimeError("User not found.")

    return result.data
