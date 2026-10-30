import requests


def fetch_mojedelo_jobs():
    all_jobs = []
    seen_ids = set()
    page_size = 20
    start_from = 0

    while True:
        response = requests.get(
            "https://api.mojedelo.com/job-ads-search",
            params={
                "jobCategoryIds": "64f003ff-6d8b-4be0-b58c-4580e4eeeb8a",
                "pageSize": page_size,
                "startFrom": start_from,
            },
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

        # Stop if the API repeats a page instead of returning new jobs.
        if added == 0:
            break

        start_from += page_size

        if start_from >= data["data"]["total"]:
            break
    return all_jobs


if __name__ == "__main__":
    jobs = fetch_mojedelo_jobs()

    print("Jobs fetched:", len(jobs))

    for job in jobs:
        print(job["id"], job["title"])
