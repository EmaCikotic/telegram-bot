import requests


def fetch_mojedelo_jobs():
    response = requests.get(
        "https://api.mojedelo.com/job-ads-search",
        params={
            "jobCategoryIds": "64f003ff-6d8b-4be0-b58c-4580e4eeeb8a",
            "pageSize": 20,
            "startFrom": 0,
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
    return data["data"]["items"]


if __name__ == "__main__":
    jobs = fetch_mojedelo_jobs()

    print("Jobs fetched:", len(jobs))

    for job in jobs:
        print(job["id"], job["title"])
