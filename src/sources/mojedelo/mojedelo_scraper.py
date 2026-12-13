import re
import unicodedata

import requests
from sources.mojedelo.mojedelo_categories import get_mojedelo_category_ids
from sources.mojedelo.mojedelo_locations import build_mojedelo_location_params


# Redne zaposlitve za nedoločen in določen čas.
REGULAR_EMPLOYMENT_TYPE_IDS = [
    "8a0a644f-addc-4610-a241-fe55b4f03b23",
    "2720dae8-824a-454f-b6a4-724ab5d3fb8f",
]


def fetch_mojedelo_jobs(category_ids, location_params=None):
    all_jobs = []
    seen_ids = set()
    page_size = 20
    start_from = 0

    while True:
        params = {
            "jobCategoryIds": ",".join(category_ids),
            "employmentTypeIds": REGULAR_EMPLOYMENT_TYPE_IDS,
            "pageSize": page_size,
            "startFrom": start_from,
        }

        if location_params:
            params.update(location_params)

        print(f"Fetching jobs from offset {start_from}...", flush=True)

        response = requests.get(
            "https://api.mojedelo.com/job-ads-search",
            params=params,
            timeout=30,
            headers={
                "tenantid": "5947a585-ad25-47dc-bff3-f08620d1ce17",
                "languageid": "db3c58e6-a083-4f72-b30b-39f2127bb18d",
                "channelid": "8805c1b8-a0a9-4f57-ad42-329af3c92a61",
            },
        )
        response.raise_for_status()

        data = response.json()
        page_jobs = data["data"]["items"]

        if not page_jobs:
            break

        added = 0

        for job in page_jobs:
            job_id = job["id"]

            if job_id in seen_ids:
                continue

            seen_ids.add(job_id)
            all_jobs.append(job)
            added += 1

        if added == 0:
            break

        start_from += page_size

        if start_from >= data["data"]["total"]:
            break

    return all_jobs


def build_mojedelo_link(job):
    title = unicodedata.normalize("NFKD", job["title"])
    title = title.encode("ascii", "ignore").decode("ascii").lower()

    title = re.sub(r"[^a-z0-9\s-]", "", title)
    slug = re.sub(r"[\s-]+", "-", title).strip("-")

    return f"https://www.mojedelo.com/oglas/{slug}/{job['id']}"


def normalize_mojedelo_job(job):
    company = job.get("company") or job.get("anonymizedCompany") or {}
    town = job.get("town") or {}

    gross_hourly_rate = job.get("grossHourlyRate")

    if gross_hourly_rate is None:
        pay = "Not specified"
    else:
        pay = f"{gross_hourly_rate} €/h bruto"

    return {
        "source": "mojedelo",
        "source_job_id": str(job["id"]),
        "title": job["title"],
        "company": company.get("name") or "Company not listed",
        "location": (
            job.get("jobLocationInput")
            or town.get("translation")
            or town.get("name")
            or "Location not specified"
        ),
        "pay": pay,
        "link": build_mojedelo_link(job),
    }


if __name__ == "__main__":
    category_ids = get_mojedelo_category_ids(["004"])
    location_params = build_mojedelo_location_params(["obalno-kraska"])

    jobs = fetch_mojedelo_jobs(
        category_ids,
        location_params=location_params,
    )

    print("Jobs fetched:", len(jobs))

    for job in jobs:
        advert = normalize_mojedelo_job(job)
        print(advert["title"], advert["location"])
