from location_catalogue import REGION_LABELS

location_options = {
    "all": [],
    "ljubljana": ["ljubljana-z-okolico"],
    "osrednjeslovenska": [
        "osrednjeslovenska",
        "ljubljana-z-okolico",
        "domzale-kamnik",
        "grosuplje-z-okolico",
        "vrhnika-z-okolico",
    ],
    "podravska": [
        "podravska",
        "maribor-z-okolico",
        "ptuj-z-okolico",
    ],
    "koroska": ["koroska"],
    "pomurska": ["pomurska"],
    "savinjska": ["savinjska"],
    "zasavska": ["zasavska"],
    "gorenjska": [
        "gorenjska",
        "kranj-z-okolico",
        "skofja-loka-z-okolico",
        "radovljica-z-okolico",
        "jesenice-z-okolico",
    ],
    "goriska": ["goriska"],
    "primorsko-notranjska": ["primorsko-notranjska"],
    "obala": [
        "koper-z-okolico",
        "izola-z-okolico",
        "piran-z-okolico",
    ],
    "obalno-kraska": [
        "obalno-kraska",
        "koper-z-okolico",
        "izola-z-okolico",
        "piran-z-okolico",
        "kras",
    ],
    "posavska": ["posavska"],
    "dolenjska": ["dolenjska"],
}

# Approximate mapping from a shared region to an e-Studentski Servis area.
STUDENT_REGION_ALIASES = {
    "jugovzhodna": "dolenjska",
}


def build_studentski_regions(regions):
    legacy_values = {value for values in location_options.values() for value in values}

    result = []

    for region in regions:
        if region in REGION_LABELS:
            source_region = STUDENT_REGION_ALIASES.get(region, region)
            values = location_options[source_region]

        elif region in legacy_values:
            # Preserve existing saved location filters.
            values = [region]

        else:
            raise ValueError(f"Unknown saved location: {region}")

        for value in values:
            if value not in result:
                result.append(value)

    return result
