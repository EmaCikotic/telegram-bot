import asyncio

from access import require_registered_user
from localization.translations import translate
from sources.studentski.categories import category_groups
from storage.filter_storage import load_database_filters, save_database_filters
from storage.language_storage import load_user_language
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import ContextTypes


def category_keyboard():
    return InlineKeyboardMarkup(
        [
            [InlineKeyboardButton(group["name"], callback_data=f"category:{code}")]
            for code, group in category_groups.items()
        ]
    )


async def categories(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await require_registered_user(update):
        return

    user_language = await asyncio.to_thread(
        load_user_language, update.effective_user.id
    )
    await update.effective_message.reply_text(
        translate(user_language, "category_choose"),
        reply_markup=category_keyboard(),
    )


async def category_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await require_registered_user(update):
        return

    query = update.callback_query
    await query.answer()
    user_language = await asyncio.to_thread(
        load_user_language, update.effective_user.id
    )

    if query.data == "category_back":
        await query.edit_message_text(
            translate(user_language, "category_choose"),
            reply_markup=category_keyboard(),
        )
        return

    code = query.data.split(":", 1)[1]
    group = category_groups.get(code)
    if group is None:
        await query.edit_message_text(translate(user_language, "category_unavailable"))
        return

    keyboard = [
        [
            InlineKeyboardButton(
                translate(user_language, "category_select_whole"),
                callback_data=f"select_category:{code}",
            )
        ]
    ]
    keyboard.extend(
        [InlineKeyboardButton(name, callback_data=f"select_category:{code}:{child}")]
        for child, name in group["children"].items()
    )
    keyboard.append(
        [
            InlineKeyboardButton(
                translate(user_language, "back"), callback_data="category_back"
            )
        ]
    )

    await query.edit_message_text(
        translate(user_language, "subcategory_choose").format(name=group["name"]),
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


async def select_category(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await require_registered_user(update):
        return

    query = update.callback_query
    await query.answer()
    user_language = await asyncio.to_thread(
        load_user_language, update.effective_user.id
    )
    parts = query.data.split(":")
    group_code = parts[1]
    group = category_groups.get(group_code)

    if group is None:
        await query.edit_message_text(translate(user_language, "category_invalid"))
        return

    if len(parts) == 3:
        child_code = parts[2]
        if child_code not in group["children"]:
            await query.edit_message_text(
                translate(user_language, "subcategory_invalid")
            )
            return
        selected_codes = [child_code]
        selected_name = group["children"][child_code]
    else:
        selected_codes = [group_code, *group["children"]]
        selected_name = group["name"]

    filters = await asyncio.to_thread(load_database_filters, update.effective_user.id)
    filters["categories"] = selected_codes
    await asyncio.to_thread(save_database_filters, update.effective_user.id, filters)

    await query.edit_message_text(
        translate(user_language, "category_saved").format(name=selected_name),
        reply_markup=InlineKeyboardMarkup(
            [
                [
                    InlineKeyboardButton(
                        translate(user_language, "category_back_to_list"),
                        callback_data="category_back",
                    )
                ]
            ]
        ),
    )
