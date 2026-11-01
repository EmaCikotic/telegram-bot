# Translate shared region names into MojeDelo's region IDs.
REGION_MAP = {
    "gorenjska": "9c7bb46c-13fd-47de-b0ec-40f14b4cf391",
    "goriska": "90d3cf26-b601-4bda-a5fa-625e36ec3012",
    "jugovzhodna": "c8932c39-8ac4-4024-be0c-0e73ca08245f",
    "koroska": "0664edbd-83da-41b5-975c-e9b6935a5ffe",
    "obalno-kraska": "71145839-3a87-48d9-a025-07b7c333fdac",
    "osrednjeslovenska": "d1dce9b1-9fa4-438b-b582-10d371d442e6",
    "podravska": "925feda0-81e2-425e-a4d3-457141156b8f",
    "pomurska": "6f410cdf-9ae8-4a7e-9944-deb71d1b3b90",
    "posavska": "b4ec6eb8-4e2f-4382-b59e-1aa72df3adbd",
    "primorsko-notranjska": "ebf16661-95dd-4ea2-8a06-611fc7ea42b9",
    "savinjska": "abb63a68-a6e4-4a90-b74a-3be4f5af2f10",
    "zasavska": "2bd5b700-fdd8-407a-be47-c7a121856244",
}


def build_mojedelo_location_params(regions):
    if not regions:
        return {}  # No location restriction.

    unsupported = [region for region in regions if region not in REGION_MAP]

    if unsupported:
        raise ValueError(
            f"MojeDelo location mapping unavailable for: {', '.join(unsupported)}"
        )

    region_ids = sorted({REGION_MAP[region] for region in regions})

    return {"regionIds": ",".join(region_ids)}
