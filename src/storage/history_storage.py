from datetime import datetime, timezone

from storage.database import get_database


# reading db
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


# saving to db


def save_sent_job(user_id, source, job_id, job_url):
    database = get_database()

    row = {
        "telegram_user_id": user_id,
        "source": source,
        "source_job_id": job_id,
        "job_url": job_url,
        "sent_at": datetime.now(timezone.utc).isoformat(),
    }

    (
        database.table("seen_jobs")
        .upsert(
            row,
            on_conflict="telegram_user_id,source,source_job_id",
            ignore_duplicates=True,
        )
        .execute()
    )


def save_initial_history(user_id, source, jobs):
    if not jobs:
        return

    database = get_database()

    rows = [
        {
            "telegram_user_id": user_id,
            "source": source,
            "source_job_id": job_id,
            "job_url": job_url,
        }
        for job_id, job_url in jobs
    ]

    (
        database.table("seen_jobs")
        .upsert(
            rows,
            on_conflict="telegram_user_id,source,source_job_id",
            ignore_duplicates=True,
        )
        .execute()
    )


def is_source_initialized(user_id, source):
    database = get_database()

    result = (
        database.table("user_source_state")
        .select("source")
        .eq("telegram_user_id", user_id)
        .eq("source", source)
        .execute()
    )

    return bool(result.data)


def mark_source_initialized(user_id, source):
    database = get_database()

    (
        database.table("user_source_state")
        .upsert(
            {
                "telegram_user_id": user_id,
                "source": source,
            },
            on_conflict="telegram_user_id,source",
            ignore_duplicates=True,
        )
        .execute()
    )


#save listing without sending
def initialize_source_history(user_id, source, adverts):
    if is_source_initialized(user_id, source):
        return False

    jobs = [(advert["source_job_id"], advert["link"]) for advert in adverts]

    save_initial_history(user_id, source, jobs)
    mark_source_initialized(user_id, source)

    return True
