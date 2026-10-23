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
        "jobs_searching": "Looking for jobs on your selected sources...",
        "jobs_found": "Found {count} matching listings.",
        "unknown_source": "Unknown source",
        "job_listing": (
            "Source: {source}\n"
            "Title: {title}\n"
            "Company: {company}\n"
            "Location: {location}\n"
            "Pay: {pay}\n"
            "Link: {link}"
        ),
        "source_filters_unavailable": (
            "{source} could not process these filters. "
            "Try another category or location."
        ),
        "source_fetch_failed": ("Could not fetch {source} jobs. Try again later."),
        "alerts_history_ready": (
            "History prepared for newly enabled sources. "
            "Future checks will send newly found listings."
        ),
        "alerts_problem": (
            "Some listings could not be checked or sent. Please try again later."
        ),
        "alerts_no_new": "Daily check complete: no new jobs found.",
        "subscription_preparing": "Pripravljam zgodovino za vir {source}...",
        "subscription_failed": (
            "Naročnine ni bilo mogoče nastaviti. Poskusite /subscribe znova pozneje."
        ),
        "subscription_enabled": "Dnevna obvestila so vključena.",
        "subscription_disabled": "Dnevna obvestila so ustavljena.",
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
        "jobs_searching": "Iščem dela v izbranih virih...",
        "jobs_found": "Najdenih ustreznih oglasov: {count}.",
        "unknown_source": "Neznan vir",
        "job_listing": (
            "Vir: {source}\n"
            "Naslov: {title}\n"
            "Podjetje: {company}\n"
            "Lokacija: {location}\n"
            "Plačilo: {pay}\n"
            "Povezava: {link}"
        ),
        "source_filters_unavailable": (
            "Vir {source} ni mogel obdelati izbranih filtrov. "
            "Poskusite drugo kategorijo ali lokacijo."
        ),
        "source_fetch_failed": (
            "Oglasov iz vira {source} ni bilo mogoče pridobiti. "
            "Poskusite znova pozneje."
        ),
        "alerts_history_ready": (
            "Zgodovina za novo vključene vire je pripravljena. "
            "Prihodnja preverjanja bodo pošiljala novo najdene oglase."
        ),
        "alerts_problem": (
            "Nekaterih oglasov ni bilo mogoče preveriti ali poslati. "
            "Poskusite znova pozneje."
        ),
        "alerts_no_new": "Dnevno preverjanje je končano: ni novih oglasov.",
        "subscription_preparing": "Pripravljam zgodovino za vir {source}...",
        "subscription_failed": (
            "Naročnine ni bilo mogoče nastaviti. Poskusite /subscribe znova pozneje."
        ),
        "subscription_enabled": "Dnevna obvestila so vključena.",
        "subscription_disabled": "Dnevna obvestila so ustavljena.",
    },
}


def translate(language, key):
    messages = TRANSLATIONS.get(
        language, TRANSLATIONS["en"]
    )  # find the requested language, if not recognized/doesn exist , use english
    return messages[key]
