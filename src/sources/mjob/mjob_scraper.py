import logging
import time

import requests
from sources.mjob.mjob_locations import build_mjob_location_params
from sources.studentski.locations import location_options

logger = logging.getLogger(__name__)


def request_mjob_page(params):
    # Retry the same page up to three times for temporary failures.
    for attempt in range(3):
        try:
            response = requests.get(
                "https://www.mjob.si/api/jobs",
                params=params,
                timeout=30,
            )

            if response.status_code in (500, 502, 503, 504):
                response.raise_for_status()

            return response

        except (
            requests.Timeout,
            requests.ConnectionError,
            requests.HTTPError,
        ):
            if attempt == 2:
                raise

            delay = 2 ** (attempt + 1)
            logger.warning(
                "Mjob page %s failed; retrying in %s seconds.",
                params["page"],
                delay,
            )
            time.sleep(delay)


def fetch_mjob_jobs(location_params=None, category_params=None):
    all_jobs = []
    seen_ids = set()
    page = 1

    while True:
        params = {
            "limit": 18,
            "page": page,
        }

        if location_params:
            params.update(location_params)

        if category_params:
            params.update(category_params)

        if location_params:
            params.update(location_params)
        response = request_mjob_page(params)
        if response.status_code == 404:
            end_data = response.json()

            if end_data.get("jobs") == [] and end_data.get("total") == 0:
                break

        response.raise_for_status()
        data = response.json()
        page_jobs = data["jobs"]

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

        page += 1
    return all_jobs


def normalize_mjob_job(job):
    information = job["information"]
    payment = information["payment"]

    rate = payment.get("netHourlyRate")
    rate_from = payment.get("netHourlyRateFrom")
    rate_to = payment.get("netHourlyRateTo")

    if rate is not None:
        pay = f"{rate:g} €/h neto"
    elif rate_from is not None and rate_to is not None:
        pay = f"{rate_from:g}–{rate_to:g} €/h neto"
    elif rate_from is not None:
        pay = f"od {rate_from:g} €/h neto"
    elif rate_to is not None:
        pay = f"do {rate_to:g} €/h neto"
    else:
        pay = "Po dogovoru"

    return {
        "source": "mjob",
        "source_job_id": str(job["id"]),
        "title": job["title"],
        "company": job["company"]["name"],
        "location": information["location"],
        "pay": pay,
        "link": (f"https://www.mjob.si/jobi-studentsko-delo/podrobnosti/{job['id']}"),
    }


def matches_mjob_pay(job, min_pay, max_pay):
    payment = job["information"]["payment"]

    rate = payment.get("netHourlyRate")
    lower = payment.get("netHourlyRateFrom")
    upper = payment.get("netHourlyRateTo")

    if rate is not None:
        return min_pay <= rate <= max_pay

    # Keep jobs with unspecified pay
    if lower is None and upper is None:
        return True

    # Keep pay ranges that overlap the selected range
    if lower is not None and lower > max_pay:
        return False

    if upper is not None and upper < min_pay:
        return False

    return True


if __name__ == "__main__":
    location_params = build_mjob_location_params(location_options["obala"])
    jobs = fetch_mjob_jobs(location_params=location_params)

    matching_jobs = [
        normalize_mjob_job(job)
        for job in jobs
        if matches_mjob_pay(job, min_pay=10, max_pay=31)
    ]

    print("Jobs fetched:", len(jobs))
    print("Matching pay:", len(matching_jobs))

    for job in matching_jobs[:5]:
        print(job)
