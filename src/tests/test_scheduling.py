from datetime import date, datetime, timezone

from scheduling import get_due_alert_date


schedule = {
    "alert_time": "18:30:00",
    "alert_timezone": "Europe/Ljubljana",
}

# In winter, Ljubljana is UTC+1.
before = datetime(2026, 10, 26, 17, 29, tzinfo=timezone.utc)
exact = datetime(2026, 10, 26, 17, 30, tzinfo=timezone.utc)
late = datetime(2026, 10, 26, 19, 0, tzinfo=timezone.utc)

assert get_due_alert_date(schedule, before) is None
assert get_due_alert_date(schedule, exact) == date(2026, 10, 26)
assert get_due_alert_date(schedule, late) == date(2026, 10, 26)

# In summer, Ljubljana is UTC+2.
summer = datetime(2026, 7, 1, 16, 30, tzinfo=timezone.utc)
assert get_due_alert_date(schedule, summer) == date(2026, 7, 1)

# UTC and the user's local calendar date can differ.
after_midnight = datetime(2026, 10, 26, 23, 15, tzinfo=timezone.utc)
assert get_due_alert_date(schedule, after_midnight) is None

print("Scheduling checks passed.")
