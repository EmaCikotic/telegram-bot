from handlers.category_handlers import (
    expand_category_selection,
    compact_category_selection,
)
from sources.studentski.categories import category_groups


# Two subcategories from different groups.
selected = {"A078", "A083"}  # Programming + sales assistance
saved = compact_category_selection(selected)

assert expand_category_selection(saved) == selected
assert "004" not in saved  # Must not select the whole IT group.
assert "010" not in saved  # Must not select the whole sales group.

# A whole group plus one subcategory from another group.
selected = set(category_groups["004"]["children"]) | {"A083"}
saved = compact_category_selection(selected)

assert "004" in saved
assert expand_category_selection(saved) == selected

# Unchecking one child must remove the whole-group code.
selected.remove("A078")
saved = compact_category_selection(selected)

assert "004" not in saved
assert "A078" not in saved
assert expand_category_selection(saved) == selected

print("Category selection checks passed.")
