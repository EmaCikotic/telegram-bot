from location_catalogue import REGION_LABELS
from sources.mjob.mjob_locations import (
    build_mjob_location_params,
    mjob_location_options,
)
from sources.studentski.locations import location_options


def main():
    # An empty selection means all locations.
    assert build_mjob_location_params([]) == {}

    # Every shared region must have a supported conversion
    for region in REGION_LABELS:
        assert build_mjob_location_params([region])

    # Jugovzhodna combines these three Mjob areas
    params = build_mjob_location_params(["jugovzhodna"])
    assert params == {"workPlaceIds": "530,53,707"}

    # Existing saved choices must keep their previous filters
    for name, saved_regions in location_options.items():
        original = saved_regions.copy()

        assert build_mjob_location_params(
            saved_regions
        ) == mjob_location_options[name]

        assert saved_regions == original

    # Returned filters must be independent of the mapping
    params["workPlaceIds"] = "changed"
    assert build_mjob_location_params(["jugovzhodna"]) == {
        "workPlaceIds": "530,53,707"
    }

    # Reject unknown or unsupported combinations.
    for regions in (
        ["unknown-region"],
        ["gorenjska", "podravska"],
    ):
        try:
            build_mjob_location_params(regions)
        except ValueError:
            pass
        else:
            raise AssertionError(f"Expected rejection for: {regions}")

    print("Mjob location checks passed.")


if __name__ == "__main__":
    main()