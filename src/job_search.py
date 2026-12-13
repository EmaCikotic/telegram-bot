"""Search both student-job sources using one user's saved filters."""

import asyncio
import logging
from urllib.parse import parse_qs, urlsplit

from sources.mjob.mjob_categories import (
    build_mjob_category_params,
    get_mjob_category_ids,
    matches_mjob_category,
)
from sources.mjob.mjob_locations import build_mjob_location_params
from sources.mjob.mjob_scraper import (
    fetch_mjob_jobs,
    matches_mjob_pay,
    normalize_mjob_job,
)

from sources.studentski.scraper import build_search_url, fetch_student_jobs
from sources.mojedelo.mojedelo_categories import get_mojedelo_category_ids
from sources.mojedelo.mojedelo_locations import build_mojedelo_location_params
from sources.mojedelo.mojedelo_scraper import (
    fetch_mojedelo_jobs,
    normalize_mojedelo_job,
)


# safe guard
def require_student_jobs(filters):
    job_types = filters.get("job_types", ["student"])

    if "student" not in job_types:
        raise ValueError("These sources provide student jobs only.")


def search_studentski_servis(filters):
    require_student_jobs(filters)
    ads = fetch_student_jobs(build_search_url(filters))
    return [
        {
            **advert,
            "source": "studentski-servis",
            "source_job_id": parse_qs(urlsplit(advert["link"]).query)["kljb"][0],
        }
        for advert in ads
    ]


def search_mjob(filters):
    require_student_jobs(filters)
    # Validate categories before requesting pages. Unsupported individual
    # categories must not turn into an unrestricted Mjob search.
    selected_ids = get_mjob_category_ids(filters["categories"])
    location_params = build_mjob_location_params(filters["regions"])
    category_params = build_mjob_category_params(selected_ids)

    jobs = fetch_mjob_jobs(
        location_params=location_params,
        category_params=category_params,
    )

    return [
        normalize_mjob_job(job)
        for job in jobs
        if job.get("active", True)
        and matches_mjob_category(job, selected_ids)
        and matches_mjob_pay(job, filters["min_pay"], filters["max_pay"])
    ]


def search_mojedelo(filters):
    if "regular" not in filters.get("job_types", ["student"]):
        raise ValueError("Select regular jobs to search MojeDelo.")

    category_ids = get_mojedelo_category_ids(filters["categories"])
    location_params = build_mojedelo_location_params(filters["regions"])

    jobs = fetch_mojedelo_jobs(
        category_ids,
        location_params=location_params,
    )

    return [normalize_mojedelo_job(job) for job in jobs]


def get_selected_searches(filters):
    selected_sources = filters.get("sources", ["studentski-servis", "mjob"])
    job_types = filters.get("job_types", ["student"])

    available = [
        ("studentski-servis", "student", search_studentski_servis),
        ("mjob", "student", search_mjob),
        ("mojedelo", "regular", search_mojedelo),
    ]

    return [
        (source, search)
        for source, job_type, search in available
        if source in selected_sources and job_type in job_types
    ]


async def search_job_sources(filters):
    sources = get_selected_searches(filters)

    if not sources:
        return [], [{"key": "sources_jobtype_mismatch", "values": {}}]

    source_labels = {
        "studentski-servis": "e-Študentski Servis",
        "mjob": "Mjob",
        "mojedelo": "MojeDelo",
    }

    results = await asyncio.gather(
        *(asyncio.to_thread(search, filters) for _, search in sources),
        return_exceptions=True,
    )

    adverts = []
    warnings = []

    for (source, _), result in zip(sources, results):
        name = source_labels[source]

        if isinstance(result, Exception):
            logging.error("%s search failed: %s", name, result)

            if isinstance(result, ValueError):
                key = "source_filters_unavailable"
            else:
                key = "source_fetch_failed"

            warnings.append({"key": key, "values": {"source": name}})
            continue

        adverts.extend(result)

    return adverts, warnings
