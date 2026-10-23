TRANSLATIONS = {
    "en": {
        "choose_language": "Choose your language:",
        "language_saved": "Language saved: English.",
        "welcome": (
            "Welcome! Choose your filters and find student jobs.\n\n"
            "/jobs — search jobs\n"
            "/settings — view your filters\n"
            "/categories — choose a job category\n"
            "/location — choose an area\n"
            "/minpay — set minimum net hourly pay\n"
            "/maxpay — set maximum net hourly pay\n"
            "/sources — choose job sources\n"
            "/language — choose your language\n"
            "/subscribe — enable daily alerts\n"
            "/unsubscribe — pause daily alerts\n"
            "/resetfilters — restore default filters"
        ),
        "all_locations": "All locations",
        "all_categories": "All categories",
        "settings": (
            "Sources: {sources}\n"
            "Locations: {locations}\n"
            "Categories: {categories}\n"
            "Minimum pay: €{min_pay}/hour\n"
            "Maximum pay: €{max_pay}/hour"
        ),
    },
    "sl": {
        "choose_language": "Izberi jezik:",
        "language_saved": "Jezik je shranjen: slovenščina.",
        "welcome": (
            "Dobrodošli! Izberite filtre in poiščite študentsko delo.\n\n"
            "/jobs — poiščite dela\n"
            "/settings — oglejte si filtre\n"
            "/categories — izberite kategorijo dela\n"
            "/location — izberite območje\n"
            "/minpay — nastavite najnižjo neto urno postavko\n"
            "/maxpay — nastavite najvišjo neto urno postavko\n"
            "/sources — izberite vire oglasov\n"
            "/language — izberite jezik\n"
            "/subscribe — vključite dnevna obvestila\n"
            "/unsubscribe — ustavite dnevna obvestila\n"
            "/resetfilters — obnovite privzete filtre"
        ),
        "all_locations": "Vse lokacije",
        "all_categories": "Vse kategorije",
        "settings": (
            "Viri: {sources}\n"
            "Lokacije: {locations}\n"
            "Kategorije: {categories}\n"
            "Najnižja postavka: {min_pay} €/uro\n"
            "Najvišja postavka: {max_pay} €/uro"
        ),
    },
}


def translate(language, key):
    messages = TRANSLATIONS.get(
        language, TRANSLATIONS["en"]
    )  # find the requested language, if not recognized/doesn exist , use english
    return messages[key]
