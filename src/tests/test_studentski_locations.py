from copy import deepcopy
from urllib.parse import parse_qs, urlsplit

from location_catalogue import REGION_LABELS
from sources.studentski.locations import (
    build_studentski_regions,
    location_options,
)
from sources.studentski.scraper import build_search_url, default_filters


def main():
    # An empty selection=all locations
    assert build_studentski_regions([]) == []

    # Every shared region must have a supported conversion
    for region in REGION_LABELS:
        assert build_studentski_regions([region])

    assert build_studentski_regions(["jugovzhodna"]) == ["dolenjska"]

    assert build_studentski_regions(["obalno-kraska"]) == [
        "obalno-kraska",
        "koper-z-okolico",
        "izola-z-okolico",
        "piran-z-okolico",
        "kras",
    ]

    # Existing saved choices must keep the same filters
    for saved_regions in location_options.values():
        original = saved_regions.copy()
        assert build_studentski_regions(saved_regions) == original
        assert saved_regions == original

    # Overlapping selections should not create duplicates
    assert build_studentski_regions(
        ["obalno-kraska", "koper-z-okolico"]
    ) == build_studentski_regions(["obalno-kraska"])

    try:
        build_studentski_regions(["unknown-region"])
    except ValueError:
        pass
    else:
        raise AssertionError("Unknown regions must be rejected.")

    # Check that the generated URL uses converted locations
    filters = deepcopy(default_filters)
    filters["regions"] = ["jugovzhodna"]
    original = deepcopy(filters)

    query = parse_qs(urlsplit(build_search_url(filters)).query)

    assert query["regija[]"] == ["dolenjska"]
    assert filters == original

    filters["regions"] = []
    query = parse_qs(urlsplit(build_search_url(filters)).query)
    assert "regija[]" not in query

    print("Studentski location checks passed.")


if __name__ == "__main__":
    main()