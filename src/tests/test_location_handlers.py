import asyncio
from copy import deepcopy
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch

from handlers import filter_handlers as handlers
from localization.translations import translate


def make_update():
    message = SimpleNamespace(reply_text=AsyncMock())

    return SimpleNamespace(
        effective_user=SimpleNamespace(id=123),
        effective_message=message,
        message=message,
    )


def make_filters():
    return {
        "regions": ["koper-z-okolico"],
        "categories": [],
        "job_types": ["regular"],
        "sources": ["mojedelo"],
        "min_pay": 7.73,
        "max_pay": 31,
    }


async def test_location(args, expected_regions, language="en"):
    update = make_update()
    context = SimpleNamespace(args=args)
    filters = make_filters()
    original = deepcopy(filters)

    with (
        patch.object(
            handlers, "require_registered_user",
            new_callable=AsyncMock, return_value=True,
        ),
        patch.object(
            handlers, "load_user_language", return_value=language,
        ),
        patch.object(
            handlers, "load_database_filters", return_value=filters,
        ) as load,
        patch.object(handlers, "save_database_filters") as save,
    ):
        await handlers.location(update, context)

        if expected_regions is None:
            load.assert_not_called()
            save.assert_not_called()
            assert filters == original

            key = "location_usage" if len(args) != 1 else "location_unknown"
            choices = ", ".join(["all", *handlers.REGION_LABELS])
            expected_reply = translate(language, key).format(choices=choices)

        else:
            expected_filters = {
                **original,
                "regions": expected_regions,
            }
            save.assert_called_once_with(123, expected_filters)

            area = (
                translate(language, "all_locations")
                if args[0].lower() == "all"
                else handlers.REGION_LABELS[args[0].lower()]
            )
            expected_reply = translate(
                language, "location_saved"
            ).format(area=area)

        update.message.reply_text.assert_awaited_once_with(expected_reply)


async def test_settings(regions, language):
    update = make_update()
    filters = make_filters()
    filters["regions"] = regions
    original = deepcopy(filters)

    with (
        patch.object(
            handlers, "require_registered_user",
            new_callable=AsyncMock, return_value=True,
        ),
        patch.object(
            handlers, "load_user_language", return_value=language,
        ),
        patch.object(
            handlers, "load_database_filters", return_value=filters,
        ),
        patch.object(
            handlers, "load_alert_schedule",
            return_value={
                "alert_time": "09:00:00",
                "alert_timezone": "Europe/Ljubljana",
            },
        ),
        patch.object(
            handlers, "get_selected_searches",
            return_value=[("mojedelo", None)],
        ),
    ):
        await handlers.settings(update, context=None)

    location_text = (
        ", ".join(handlers.REGION_LABELS.get(r, r) for r in regions)
        if regions
        else translate(language, "all_locations")
    )

    expected_reply = translate(language, "settings").format(
        job_types=translate(language, "job_type_regular"),
        alert_time="09:00",
        alert_timezone="Europe/Ljubljana",
        sources="MojeDelo",
        locations=location_text,
        categories=translate(language, "all_categories"),
    )

    update.message.reply_text.assert_awaited_once_with(expected_reply)
    assert filters == original


async def test_access_guard():
    for handler in (handlers.location, handlers.settings):
        update = make_update()

        with (
            patch.object(
                handlers, "require_registered_user",
                new_callable=AsyncMock, return_value=False,
            ),
            patch.object(handlers, "load_database_filters") as load,
            patch.object(handlers, "save_database_filters") as save,
        ):
            await handler(update, SimpleNamespace(args=["gorenjska"]))

            load.assert_not_called()
            save.assert_not_called()
            update.message.reply_text.assert_not_awaited()


async def main():
    for language in ("en", "sl"):
        for region in handlers.REGION_LABELS:
            await test_location([region], [region], language)

        await test_location(["all"], [], language)
        await test_location(["GORENJSKA"], ["gorenjska"], language)

        for args in ([], ["unknown"], ["obala"], ["all", "gorenjska"]):
            await test_location(args, None, language)

        for regions in (
            [],
            ["jugovzhodna"],
            ["obalno-kraska"],
            ["koper-z-okolico", "izola-z-okolico"],
            ["dolenjska"],
        ):
            await test_settings(regions, language)

    await test_access_guard()
    print("Location and settings handler checks passed.")


if __name__ == "__main__":
    asyncio.run(main())