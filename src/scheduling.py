from datetime import time
from zoneinfo import ZoneInfo


# Check whether the user's daily alert time has arrived in their timezone.
# Return their local date if due, or None if it is too early.
# This function does not send messages or access the database.
def get_due_alert_date(schedule, now):
    if now.tzinfo is None or now.utcoffset() is None:
        raise ValueError("Current time must include a timezone.")

    local_now = now.astimezone(ZoneInfo(schedule["alert_timezone"]))
    alert_time = time.fromisoformat(schedule["alert_time"])

    if local_now.time() < alert_time:
        return None

    return local_now.date()
