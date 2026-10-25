import asyncio

from access import require_registered_user
from localization.translations import translate
from sources.studentski.categories import category_groups
from storage.filter_storage import (
    load_database_filters,
    save_database_categories,
)
from storage.language_storage import load_user_language
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import ContextTypes


def expand_category_selection(codes):
    all_children = {
        child_code
        for group in category_groups.values()
        for child_code in group["children"]
    }

    # An empty saved filter currently means all categories.
    if not codes:
        return all_children

    selected = set()

    for code in codes:
        if code in category_groups:
            selected.update(category_groups[code]["children"])
        elif code in all_children:
            selected.add(code)
        else:
            raise ValueError(f"Unknown category code: {code}")

    return selected


def compact_category_selection(selected):
    codes = []

    for group_code, group in category_groups.items():
        children = set(group["children"])

        if children.issubset(selected):
            codes.append(group_code)
            codes.extend(group["children"])
        else:
            codes.extend(
                child_code for child_code in group["children"] if child_code in selected
            )

    return codes


def category_keyboard(selected, user_language):
    keyboard = []

    for code, group in category_groups.items():
        selected_count = len(set(group["children"]) & selected)
        if selected_count == len(group["children"]):
            marker = "✅"
        elif selected_count > 0:
            marker = "◐"
        else:
            marker = "⬜"

        button = InlineKeyboardButton(
            text=f"{marker} {group['name']}",
            callback_data=f"category:{code}",
        )
        keyboard.append([button])

    category_save = InlineKeyboardButton(
        text=translate(user_language, "category_save"),
        callback_data="category_save",
    )
    category_cancel = InlineKeyboardButton(
        text=translate(user_language, "category_cancel"),
        callback_data="category_cancel",
    )

    keyboard.append([category_save, category_cancel])
    return InlineKeyboardMarkup(keyboard)


def subcategory_keyboard(group_code, selected, user_language):

    group = category_groups[group_code]
    keyboard = []

    # select the whole category
    all_selected = set(group["children"]).issubset(selected)
    marker = "✅" if all_selected else "⬜"

    keyboard.append(
        [
            InlineKeyboardButton(
                text=(f"{marker} {translate(user_language, 'category_select_whole')}"),
                callback_data=f"select_category:{group_code}",
            )
        ]
    )

    for child_code, child_name in group["children"].items():
        if child_code in selected:
            marker = "✅"
        else:
            marker = "⬜"

        button = InlineKeyboardButton(
            text=f"{marker} {child_name}",
            callback_data=f"select_category:{group_code}:{child_code}",
        )
        keyboard.append([button])

    keyboard.append(
        [
            InlineKeyboardButton(
                text=translate(user_language, "back"),
                callback_data="category_back",
            )
        ]
    )

    keyboard.append(
        [
            InlineKeyboardButton(
                text=translate(user_language, "category_save"),
                callback_data="category_save",
            ),
            InlineKeyboardButton(
                text=translate(user_language, "category_cancel"),
                callback_data="category_cancel",
            ),
        ]
    )
    return InlineKeyboardMarkup(keyboard)


async def categories(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await require_registered_user(update):
        return

    user_id = update.effective_user.id

    user_language = await asyncio.to_thread(load_user_language, user_id)
    filters = await asyncio.to_thread(load_database_filters, user_id)

    context.user_data["category_draft"] = expand_category_selection(
        filters["categories"]
    )

    message = await update.effective_message.reply_text(
        translate(user_language, "category_choose"),
        reply_markup=category_keyboard(
            context.user_data["category_draft"],
            user_language,
        ),
    )

    context.user_data["category_message_id"] = message.message_id


async def category_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await require_registered_user(update):
        return

    query = update.callback_query
    await query.answer()
    user_language = await asyncio.to_thread(
        load_user_language, update.effective_user.id
    )
    selected = context.user_data.get("category_draft")

    if selected is None or query.message.message_id != context.user_data.get(
        "category_message_id"
    ):
        await query.edit_message_text(translate(user_language, "category_menu_expired"))
        return

    if query.data == "category_back":
        await query.edit_message_text(
            translate(user_language, "category_choose"),
            reply_markup=category_keyboard(selected, user_language),
        )
        return

    code = query.data.split(":", 1)[1]
    group = category_groups.get(code)
    if group is None:
        await query.edit_message_text(translate(user_language, "category_unavailable"))
        return

    await query.edit_message_text(
        translate(user_language, "subcategory_choose").format(name=group["name"]),
        reply_markup=subcategory_keyboard(code, selected, user_language),
    )


async def select_category(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await require_registered_user(update):
        return

    query = update.callback_query
    await query.answer()
    user_language = await asyncio.to_thread(
        load_user_language, update.effective_user.id
    )

    selected = context.user_data.get("category_draft")

    if selected is None or query.message.message_id != context.user_data.get(
        "category_message_id"
    ):
        await query.edit_message_text(translate(user_language, "category_menu_expired"))
        return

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

        if child_code in selected:
            selected.remove(child_code)
        else:
            selected.add(child_code)

    else:
        children = set(group["children"])

        if children.issubset(selected):
            selected.difference_update(children)
        else:
            selected.update(children)

    await query.edit_message_text(
        translate(user_language, "subcategory_choose").format(name=group["name"]),
        reply_markup=subcategory_keyboard(group_code, selected, user_language),
    )


async def category_actions(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await require_registered_user(update):
        return

    query = update.callback_query
    await query.answer()

    user_language = await asyncio.to_thread(
        load_user_language, update.effective_user.id
    )
    selected = context.user_data.get("category_draft")

    if selected is None or query.message.message_id != context.user_data.get(
        "category_message_id"
    ):
        await query.edit_message_text(translate(user_language, "category_menu_expired"))
        return

    if query.data == "category_cancel":
        message_key = "category_selection_cancelled"

    elif query.data == "category_save":
        if not selected:
            await query.message.reply_text(
                translate(user_language, "category_selection_empty")
            )
            return

        category_codes = compact_category_selection(selected)

        await asyncio.to_thread(
            save_database_categories,
            update.effective_user.id,
            category_codes,
        )
        message_key = "category_selection_saved"

    else:
        return

    # Clear the draft only after cancellation or a successful save.
    context.user_data.pop("category_draft", None)
    context.user_data.pop("category_message_id", None)

    await query.edit_message_text(translate(user_language, message_key))
