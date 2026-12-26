from telegram import BotCommand, BotCommandScopeChat, MenuButtonCommands

COMMAND_DESCRIPTIONS = {
    "en": {
        "start": "Welcome and instructions",
        "help": "How to use the bot",
        "alerttime": "Choose your daily alert time",
        "jobs": "Find matching jobs",
        "settings": "View your filters",
        "categories": "Choose a job category",
        "location": "Choose an area",
        "minpay": "Set minimum net hourly pay",
        "maxpay": "Set maximum net hourly pay",
        "source": "Choose job sources",
        "language": "Change language",
        "subscribe": "Enable daily alerts",
        "unsubscribe": "Pause daily alerts",
        "resetfilters": "Restore default filters",
        "jobtype": "Choose job types",
    },
    "sl": {
        "start": "Dobrodošlica in navodila",
        "help": "Navodila za uporabo bota",
        "alerttime": "Izberite čas dnevnih obvestil",
        "jobs": "Poiščite ustrezna dela",
        "settings": "Oglejte si filtre",
        "categories": "Izberite kategorijo dela",
        "location": "Izberite območje",
        "minpay": "Nastavite minimalno neto urno postavko",
        "maxpay": "Nastavite maksimalno neto urno postavko",
        "source": "Izberite vire oglasov",
        "language": "Spremenite jezik",
        "subscribe": "Vključite dnevna obvestila",
        "unsubscribe": "Ustavite dnevna obvestila",
        "resetfilters": "Obnovite privzete filtre",
        "jobtype": "Izberite vrsto zaposlitve",
    },
}


async def update_command_menu(bot, chat_id, user_language):
    descriptions = COMMAND_DESCRIPTIONS.get(user_language, COMMAND_DESCRIPTIONS["en"])

    commands = [
        BotCommand(command, description)
        for command, description in descriptions.items()
    ]

    # Set descriptions for this chat, using the saved language.
    await bot.set_my_commands(
        commands=commands,
        scope=BotCommandScopeChat(chat_id=chat_id),
    )

    # Make the button beside the input field open the command list.
    await bot.set_chat_menu_button(
        chat_id=chat_id,
        menu_button=MenuButtonCommands(),
    )
