from database import get_database
import os
from filter_storage import load_database_filters, save_database_filters


database = get_database()

owner_user_id = os.getenv("OWNER_USER_ID")


if not owner_user_id:
    raise SystemExit("No user id in .env")

owner_user_id = int(owner_user_id)

filters = load_database_filters(owner_user_id)


original_min_pay = filters["min_pay"]
filters["min_pay"] = 10


try:
    save_database_filters(owner_user_id, filters)
    updated = load_database_filters(owner_user_id)
    print("Updated minimum:", updated["min_pay"])
finally:
    filters["min_pay"] = original_min_pay
    save_database_filters(owner_user_id, filters)

# print("Database connection successful.")
# print("Rows returned:", len(result.data))
