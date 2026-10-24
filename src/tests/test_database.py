import os

from storage.database import get_database
from storage.history_storage import load_seen_job_ids

database = get_database()

owner_user_id = os.getenv("OWNER_USER_ID")


if not owner_user_id:
    raise SystemExit("No user id in .env")

owner_user_id = int(owner_user_id)

seen_ids = load_seen_job_ids(owner_user_id, "studentski-servis")

print(len(seen_ids))
