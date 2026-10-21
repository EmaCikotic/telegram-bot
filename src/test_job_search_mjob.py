import asyncio

from job_search import search_job_sources
from locations import location_options


async def main():
    filters = {
        "categories": ["A078"],
        "regions": [],
        "min_pay": 10,
        "max_pay": 31,
        "sources": ["studentski-servis"],
    }

    ads, warnings = await search_job_sources(filters)

    for warning in warnings:
        print("WARNING:", warning)

    print("Matching listings:", len(ads))

    for advert in ads:
        print(
            advert["source"],
            advert["title"],
            advert["location"],
            advert["pay"],
        )


if __name__ == "__main__":
    asyncio.run(main())
