from database import get_database


def load_seen_job_ids(user_id, source):
    database = get_database()

    result = (
        database.table("seen_jobs")
        .select("source_job_id")
        .eq("telegram_user_id", user_id)
        .eq("source", source)
        .execute()
    )

    seen_ids = set()

    for row in result.data:
        seen_ids.add(row["source_job_id"])

    return seen_ids
