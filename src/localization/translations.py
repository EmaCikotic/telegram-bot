TRANSLATIONS = {
    "en": {
        "choose_language": "Choose your language:",
        "language_saved": "Language saved: English.",
        "help": (
            "How to use the bot\n\n"
            "/jobtype — choose student jobs, regular jobs, or both.\n"
            "/source — choose where to search. e-Študentski Servis "
            "and Mjob provide student jobs; MojeDelo provides regular jobs. "
            "A source is active when it matches your chosen job types.\n\n"
            "/categories — choose job categories and save your selection.\n"
            "/location — list the 12 Slovenian regions.\n"
            "/location obalno-kraska — choose a region.\n"
            "/location all — search all locations.\n"
            "/minpay and /maxpay — set net hourly pay limits "
            "for student jobs on e-Študentski Servis and Mjob.\n"
            "/settings — check your current settings and active sources.\n"
            "/jobs — search using your saved filters.\n\n"
            "Daily alerts\n"
            "/alerttime 9:00 — set your daily alert time to 09:00 "
            "in the timezone shown in /settings.\n"
            "/subscribe — enable daily alerts. The first setup records "
            "existing listings so you receive new ones afterward.\n"
            "Checks run every 15 minutes, so delivery may be later "
            "than your chosen time. A completed daily check is not "
            "repeated just because you change the time.\n"
            "/unsubscribe — pause daily alerts.\n\n"
            "/language — change language.\n"
            "/resetfilters — restore default search filters. "
            "Your alert time stays unchanged.\n"
            "/start — show the welcome message.\n"
            "/help — show these instructions."
        ),
        "welcome": (
            "Welcome! Choose your filters and find jobs.\n\n"
            "/help — how to use the bot\n"
            "/jobs — search jobs\n"
            "/alerttime — choose your daily alert time\n"
            "/settings — view your filters\n"
            "/categories — choose a job category\n"
            "/location — choose an area\n"
            "/minpay — set minimum net hourly pay\n"
            "/maxpay — set maximum net hourly pay\n"
            "/source — choose job source/s\n"
            "/language — choose your language\n"
            "/subscribe — enable daily alerts\n"
            "/unsubscribe — pause daily alerts\n"
            "/resetfilters — restore default filters\n"
            "/jobtype — choose student or regular jobs\n"
        ),
        "all_locations": "All locations",
        "all_categories": "All categories",
        "settings": (
            "Job types: {job_types}\n"
            "Daily alert time: {alert_time} ({alert_timezone})\n"
            "Active sources: {sources}\n"
            "Locations: {locations}\n"
            "Categories: {categories}"
        ),
        "settings_student_pay": (
            "Student minimum net pay: €{min_pay}/hour\n"
            "Student maximum net pay: €{max_pay}/hour"
        ),
        "jobs_searching": "Looking for jobs on your selected source/s...",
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
        "subscription_preparing": "Preparing history for {source}...",
        "subscription_failed": "Could not complete subscription setup. Please try /subscribe again later.",
        "subscription_enabled": "Daily alerts enabled.",
        "subscription_disabled": "Daily alerts paused.",
        "category_choose": "Choose a job category:",
        "category_unavailable": "This category is no longer available. Use /categories.",
        "category_select_whole": "Select the whole category",
        "subcategory_choose": "Choose a subcategory: {name}",
        "category_invalid": "Invalid category. Use /categories.",
        "subcategory_invalid": "Invalid subcategory. Use /categories.",
        "category_saved": "Saved selection: {name}\nUse /jobs to search.",
        "category_back_to_list": "Back to categories",
        "back": "Back",
        "invalid_selection": "Invalid selection.",
        "registration_required": "Please send /start in a private chat first.",
        "private_chat_required": "Please message me in a private chat to use the bot.",
        "minpay_usage": "Usage: /minpay 10",
        "minpay_number": "Enter a number, for example: /minpay 10",
        "minpay_invalid": "The minimum net hourly pay must be a finite number between zero and the current maximum: {max_pay}.",
        "minpay_saved": "Minimum pay set to €{pay:g}/hour (net).",
        "maxpay_usage": "Usage: /maxpay 20",
        "maxpay_number": "Enter a number, for example: /maxpay 20",
        "maxpay_invalid": "The maximum net hourly pay must be finite and at least the current minimum: {min_pay}.",
        "maxpay_saved": "Maximum pay set to €{pay:g}/hour (net).",
        "location_usage": "Usage: /location <area>\nAvailable: {choices}",
        "location_unknown": "Unknown location.\nAvailable: {choices}",
        "location_saved": "Location set to: {area}. Use /jobs to search.",
        "resetfilters_usage": "Usage: /resetfilters",
        "resetfilters_saved": "Filters reset to defaults. Use /settings to view them.",
        "sources_choose": "Current sources: {sources}\nChoose your job sources:",
        "sources_both": "Both student sources",
        "sources_only": "{source} only",
        "sources_saved": "Saved sources: {sources}",
        "category_save": "Save selection",
        "category_cancel": "Cancel",
        "category_menu_expired": "This menu has expired. Open /categories again.",
        "category_selection_saved": "Categories saved. Use /settings to review them or /jobs to search.",
        "category_selection_cancelled": "Selection cancelled. Your saved categories are unchanged.",
        "category_selection_empty": "Select at least one category before saving.",
        "job_type_student": "Student jobs",
        "job_type_regular": "Regular jobs",
        "job_types_choose": "Choose the jobs you want:",
        "job_types_both": "Student and regular jobs",
        "job_types_coming_soon": "{label} — coming soon",
        "job_types_unavailable": "Regular-job sources are not available yet. Your preference has not changed.",
        "job_types_saved": "Saved job preference: {job_types}",
        "alerttime_current": (
            "Daily alert time: {time} ({timezone}).\n"
            "Change it with /alerttime 18 or /alerttime 18:30."
        ),
        "alerttime_invalid": "Enter a valid time, for example /alerttime 18 or /alerttime 18:30.",
        "alerttime_saved": (
            "Daily alert time saved: {time} ({timezone}). "
            "Delivery may occur after this time."
        ),
        "sources_all": "All sources",
        "sources_jobtype_mismatch": (
            "Your selected sources do not support your chosen job type. "
            "Update /source or /jobtype."
        ),
        "no_active_sources": "None — check /source and /jobtype",
    },
    "sl": {
        "choose_language": "Izberi jezik:",
        "language_saved": "Jezik je shranjen: slovenščina.",
        "help": (
            "Kako uporabljati bota\n\n"
            "/help — navodila za uporabo bota\n"
            "/jobtype — izberi študentska dela, redne zaposlitve ali oboje.\n"
            "/source — izberi vire oglasov. e-Študentski Servis in Mjob "
            "ponujata študentska dela, MojeDelo pa redne zaposlitve. "
            "Vir je aktiven, ko ustreza izbranim vrstam dela.\n\n"
            "/categories — izberi kategorije dela in shrani izbiro.\n"
            "/location — prikaži 12 slovenskih regij.\n"
            "/location obalno-kraska — izberi regijo.\n"
            "/location all — išči po vseh lokacijah.\n"
            "/minpay in /maxpay — nastavi omejitve neto urne postavke "
            "za študentska dela na e-Študentskem Servisu in Mjob.\n"
            "/settings — preveri nastavitve in aktivne vire.\n"
            "/jobs — poišči oglase s shranjenimi filtri.\n\n"
            "Dnevna obvestila\n"
            "/alerttime 9:00 — nastavi čas obvestil na 09:00 "
            "v časovnem pasu, prikazanem v /settings.\n"
            "/subscribe — vklopi dnevna obvestila. Ob prvi nastavitvi "
            "bot zabeleži obstoječe oglase, nato pošilja nove.\n"
            "Preverjanje poteka vsakih 15 minut, zato lahko obvestilo "
            "prispe po izbrani uri. Če je dnevno preverjanje že zaključeno, "
            "ga sprememba ure ne sproži ponovno.\n"
            "/unsubscribe — ustavi dnevna obvestila.\n\n"
            "/language — spremeni jezik.\n"
            "/resetfilters — obnovi privzete filtre iskanja. "
            "Čas obvestil ostane nespremenjen.\n"
            "/start — prikaži pozdravno sporočilo.\n"
            "/help — prikaži ta navodila."
        ),
        "welcome": (
            "Dobrodošli! Izberite filtre in poiščite delo.\n\n"
            "/jobs — poiščite dela\n"
            "/alerttime — izberite čas dnevnih obvestil\n"
            "/settings — oglejte si filtre\n"
            "/categories — izberite kategorijo dela\n"
            "/location — izberite območje\n"
            "/minpay — nastavite najnižjo neto urno postavko\n"
            "/maxpay — nastavite najvišjo neto urno postavko\n"
            "/source — izberite vire oglasov\n"
            "/language — izberite jezik\n"
            "/subscribe — vključite dnevna obvestila\n"
            "/unsubscribe — ustavite dnevna obvestila\n"
            "/resetfilters — obnovite privzete filtre\n"
            "/jobtype — izberite študentska dela ali redne zaposlitve\n"
        ),
        "all_locations": "Vse lokacije",
        "all_categories": "Vse kategorije",
        "settings": (
            "Vrste zaposlitve: {job_types}\n"
            "Čas dnevnih obvestil: {alert_time} ({alert_timezone})\n"
            "Aktivni viri: {sources}\n"
            "Lokacije: {locations}\n"
            "Kategorije: {categories}"
        ),
        "settings_student_pay": (
            "Najnižja neto študentska postavka: {min_pay} €/uro\n"
            "Najvišja neto študentska postavka: {max_pay} €/uro"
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
        "category_choose": "Izberite kategorijo dela:",
        "category_unavailable": "Kategorija ni več na voljo. Uporabite /categories.",
        "category_select_whole": "Izberite celotno kategorijo",
        "subcategory_choose": "Izberite podkategorijo: {name}",
        "category_invalid": "Neveljavna kategorija. Uporabite /categories.",
        "subcategory_invalid": "Neveljavna podkategorija. Uporabite /categories.",
        "category_saved": "Shranjena izbira: {name}\nZa iskanje uporabite /jobs.",
        "category_back_to_list": "Nazaj na kategorije",
        "back": "Nazaj",
        "invalid_selection": "Neveljavna izbira.",
        "registration_required": "Najprej pošljite /start v zasebnem pogovoru.",
        "private_chat_required": "Za uporabo bota mi pišite v zasebnem pogovoru.",
        "minpay_usage": "Uporaba: /minpay 10",
        "minpay_number": "Vnesite število, na primer: /minpay 10",
        "minpay_invalid": "Najnižja neto urna postavka mora biti končno število med nič in trenutno najvišjo postavko: {max_pay}.",
        "minpay_saved": "Najnižja neto urna postavka je nastavljena na {pay:g} €/uro.",
        "maxpay_usage": "Uporaba: /maxpay 20",
        "maxpay_number": "Vnesite število, na primer: /maxpay 20",
        "maxpay_invalid": "Najvišja neto urna postavka mora biti končno število in ne sme biti nižja od trenutne najnižje postavke: {min_pay}.",
        "maxpay_saved": "Najvišja neto urna postavka je nastavljena na {pay:g} €/uro.",
        "location_usage": "Uporaba: /location <območje>\nNa voljo: {choices}",
        "location_unknown": "Neznana lokacija.\nNa voljo: {choices}",
        "location_saved": "Lokacija je nastavljena na: {area}. Za iskanje uporabite /jobs.",
        "resetfilters_usage": "Uporaba: /resetfilters",
        "resetfilters_saved": "Filtri so ponastavljeni na privzete vrednosti. Oglejte si jih z /settings.",
        "sources_choose": "Trenutni viri: {sources}\nIzberite vire oglasov:",
        "sources_both": "Oba študentska vira",
        "sources_only": "Samo {source}",
        "sources_saved": "Shranjeni viri: {sources}",
        "category_save": "Shrani izbiro",
        "category_cancel": "Prekliči",
        "category_menu_expired": "Ta meni ni več veljaven. Znova odprite /categories.",
        "category_selection_saved": "Kategorije so shranjene. Preverite jih z /settings ali poiščite dela z /jobs.",
        "category_selection_cancelled": "Izbira je preklicana. Shranjene kategorije ostajajo nespremenjene.",
        "category_selection_empty": "Pred shranjevanjem izberite vsaj eno kategorijo.",
        "job_type_student": "Študentska dela",
        "job_type_regular": "Redne zaposlitve",
        "job_types_choose": "Izberite, katera dela želite iskati:",
        "job_types_both": "Študentska dela in redne zaposlitve",
        "job_types_coming_soon": "{label} — kmalu",
        "job_types_unavailable": "Viri za redne zaposlitve še niso na voljo. Vaša izbira ostaja nespremenjena.",
        "job_types_saved": "Shranjena izbira: {job_types}",
        "alerttime_current": (
            "Čas dnevnih obvestil: {time} ({timezone}).\n"
            "Spremenite ga z /alerttime 18 ali /alerttime 18:30."
        ),
        "alerttime_invalid": "Vnesite veljaven čas, na primer /alerttime 18 ali /alerttime 18:30.",
        "alerttime_saved": (
            "Čas dnevnih obvestil je shranjen: {time} ({timezone}). "
            "Obvestila lahko prispejo pozneje."
        ),
        "sources_all": "Vsi viri",
        "sources_jobtype_mismatch": (
            "Izbrani viri ne podpirajo izbrane vrste zaposlitve. "
            "Spremeni izbiro z /source ali /jobtype."
        ),
        "no_active_sources": "Ni aktivnih virov — preveri /source in /jobtype",
    },
}


def translate(language, key):
    messages = TRANSLATIONS.get(
        language, TRANSLATIONS["en"]
    )  # find the requested language, if not recognized/doesn exist , use english
    return messages[key]
