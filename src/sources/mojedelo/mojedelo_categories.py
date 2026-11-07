from sources.studentski.categories import category_groups

# Map the bot's category groups to MojeDelo category IDs.
CATEGORY_MAP = {
    # Computing and programming
    "004": ["64f003ff-6d8b-4be0-b58c-4580e4eeeb8a"],
    # Hospitality and tourism
    "013": ["b93f5a2e-edff-4a0a-9356-ce4436cc32c2"],
    # Administration
    "003": ["c9749e1f-8619-40e6-85dd-1a091ef54730"],
    # Design
    "015": ["4226bd0b-1e7d-40b9-adf6-d60516676852"],
    # Healthcare and pharmacy
    "012": [
        "5417bb80-2802-41c5-a89e-c6acd2e9b5d7",
        "1d854237-5ab1-4986-ba5c-40663b4191bb",
    ],
    # sales and retail
    "010": [
        "075171ea-d2c3-46f5-baac-e565ab556bda",
        "357354d3-3902-4f06-86b1-a81d1d238caf",
    ],
    # Education, translation, and coaching
    "009": ["5022c5c2-029d-4949-a69a-9e156f82747d"],
    # Marketing and sales
    "007": [
        "c5af8f46-57bb-45e9-9e66-9cd0ebd562a0",
        "075171ea-d2c3-46f5-baac-e565ab556bda",
    ],
}


def get_mojedelo_category_ids(category_codes):
    category_ids = set()
    covered_children = set()

    # A selected whole group already covers its children.
    for code in category_codes:
        if code in CATEGORY_MAP:
            category_ids.update(CATEGORY_MAP[code])
            covered_children.update(category_groups[code]["children"])

    unsupported = [
        code
        for code in category_codes
        if code not in CATEGORY_MAP and code not in covered_children
    ]

    if unsupported:
        raise ValueError(
            f"MojeDelo category mapping unavailable for: {', '.join(unsupported)}"
        )

    return sorted(category_ids)
