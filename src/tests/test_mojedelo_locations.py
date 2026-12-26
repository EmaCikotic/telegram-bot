from location_catalogue import REGION_LABELS
from sources.mojedelo.mojedelo_locations import (
    REGION_MAP,
    build_mojedelo_location_params,
)
from sources.studentski.locations import location_options


def main():
    # The source mapping must cover exactly the shared catalogue.
    assert set(REGION_MAP) == set(REGION_LABELS)
    assert len(set(REGION_MAP.values())) == 12

    # An empty selection means all locations
    assert build_mojedelo_location_params([]) == {}

    # Every shared region must produce its corresponding ID
    for region, region_id in REGION_MAP.items():
        assert build_mojedelo_location_params([region]) == {"regionIds": region_id}

    # Check the Jugovzhodna mapping explicitly
    assert build_mojedelo_location_params(["jugovzhodna"]) == {
        "regionIds": "c8932c39-8ac4-4024-be0c-0e73ca08245f"
    }

    # Supported old choices must retain their region mapping
    for name, saved_regions in location_options.items():
        if name not in REGION_MAP:
            continue

        original = saved_regions.copy()

        assert build_mojedelo_location_params(saved_regions) == {
            "regionIds": REGION_MAP[name]
        }

        assert saved_regions == original

    # Combine regions and remove duplicate selections
    regions = ["gorenjska", "podravska", "gorenjska"]
    original = regions.copy()

    expected_ids = sorted(
        {
            REGION_MAP["gorenjska"],
            REGION_MAP["podravska"],
        }
    )

    assert build_mojedelo_location_params(regions) == {
        "regionIds": ",".join(expected_ids)
    }
    assert regions == original

   
    invalid_choices = [
        ["unknown-region"],
        ["gorenjska", "unknown-region"],
        location_options["ljubljana"],
        location_options["obala"],
        location_options["dolenjska"],
    ]

    for regions in invalid_choices:
        try:
            build_mojedelo_location_params(regions)
        except ValueError:
            pass
        else:
            raise AssertionError(f"Expected rejection for: {regions}")

    print("MojeDelo location checks passed.")


if __name__ == "__main__":
    main()
