import json
import os
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from storage.database import get_database

database = get_database()

owner_id = os.getenv("OWNER_USER_ID")

if not owner_id:
    raise SystemExit("No OWNER_USER_ID in .env")

owner_id = int(owner_id)

PROJECT_ROOT = Path(__file__).resolve().parents[2]  # finds the folder
history_file = PROJECT_ROOT / "data" / "github-job-history.json"


history_text = history_file.read_text(encoding="utf-8")
links = json.loads(history_text)

print("History links:", len(links))

rows = []
seen_ids = set()

for link in links:
    parts = urlsplit(link)  # split url into pieces
    params = parse_qs(parts.query)  # turn into dictionary
    job_id = params["kljb"][0]  # kljb is the job identifier from the url
    print(job_id)

    # history record
    if job_id in seen_ids:
        continue

    seen_ids.add(job_id)

    row = {
        "telegram_user_id": owner_id,
        "source": "studentski-servis",
        "source_job_id": job_id,
        "job_url": link,
    }

    rows.append(row)

lenght = len(rows)


# write to db
result = (
    database.table("seen_jobs")
    .upsert(  # if job history record doesnt exist, insert it if it does skip and leave unchanged
        rows,
        on_conflict="telegram_user_id,source,source_job_id",
        ignore_duplicates=True,
    )
    .execute()
)
