TRANSLATIONS = {
    "en": {
        "choose_language": "Choose your language:",
        "language_saved": "Language saved: English.",
    },
    "sl": {
        "choose_language": "Izberi jezik:",
        "language_saved": "Jezik je shranjen: slovenščina.",
    },
}


def translate(language, key):
    messages = TRANSLATIONS.get(
        language, TRANSLATIONS["en"]
    )  # find the requested language, if not recognized/doesn exist , use english
    return messages[key]
