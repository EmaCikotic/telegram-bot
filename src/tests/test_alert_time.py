from handlers.schedule_handlers import parse_alert_time

valid_inputs = {
    "18": "18:00:00",
    "18:30": "18:30:00",
    "8": "08:00:00",
    "08:05": "08:05:00",
    "0": "00:00:00",
    "23:59": "23:59:00",
}

for value, expected in valid_inputs.items():
    assert parse_alert_time(value) == expected, value

for value in ("24", "-1", "18:60", "18:-1", "hello", "", "18:30:00"):
    try:
        parse_alert_time(value)
    except ValueError:
        pass
    else:
        raise AssertionError(f"Invalid time accepted: {value}")

print("Alert-time parser checks passed.")
