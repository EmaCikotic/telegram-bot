# Telegram Job Bot

A Python Telegram bot that finds student jobs on e-Študentski Servis and Mjob, and regular jobs on MojeDelo. Each user has their own filters, source choices, job-type preference, subscription, and job history. New users start with student jobs and IT filters.

## Features

- `/start` — register and create default filters
- `/help` — show instructions in English or Slovenian
- `/jobs` — search selected job sources using saved filters
- `/subscribe` — enable daily alerts
- `/unsubscribe` — pause alerts without losing history
- `/alerttime` — view or change your preferred daily alert time
- `/source` — choose a single website, both student sources, or all three sources
- `/jobtype` — choose student jobs, regular jobs, or both
- `/language` — choose English or Slovenian
- Saved source, language, and job-type preferences for each user
- Telegram command menu with English and Slovenian descriptions
- Editable student net hourly pay limits and location filters
- `/settings` shows active sources and displays pay limits when student searches are active
- Multiple category/subcategory selections with Save and Cancel
- Personal settings and history stored in Supabase
- Daily alerts skip previously recorded listings
- Private-chat access for registered users
- Interactive bot hosted on Render

## Search filters

- `/settings` — show current filters
- `/minpay 10` — set minimum student net hourly pay
- `/maxpay 20` — set maximum student net hourly pay
- `/location` — list the 12 Slovenian regions
- `/location obalno-kraska` — select a region
- `/location all` — search all locations
- `/categories` — select multiple categories or subcategories
- `/resetfilters` — restore defaults

Filters are saved separately for each user and used by both `/jobs` and daily alerts.

### Job-type and source choices

Use `/jobtype` to choose **Student jobs**, **Regular jobs**, or **Student and regular jobs**. The preference is stored in `user_filters.job_types`.

Use `/source` to choose e-Študentski Servis only, Mjob only, MojeDelo only, both student sources, or all sources. Website choices are saved separately from the job-type preference.

Searches and alert setup use the intersection of those choices.

| Job-type preference | Eligible selected sources |
| --- | --- |
| Student jobs | e-Študentski Servis and Mjob |
| Regular jobs | MojeDelo |
| Student and regular jobs | Any of the three sources |

Changing job types preserves the saved website choices. For example, selecting both job types while keeping **MojeDelo only** selected searches MojeDelo. Choose **All sources** as well to search all three.

`/settings` displays **Active sources**, based on that intersection. If the combination has no compatible source, the bot asks the user to update `/source` or `/jobtype`.

MojeDelo requests permanent and fixed-term employment. Internships, contract work, student work, and occasional pensioner work are outside the current regular-employment selection. Job types describe the work a user wants to find.

### Pay filters

`/minpay` and `/maxpay` apply to student net hourly pay. The two student pay-limit lines appear in `/settings` when at least one student source is active.

MojeDelo displays `grossHourlyRate` as a gross hourly rate when supplied, with `Not specified` as the fallback. MojeDelo searches do not apply the student net pay limits. Monthly salary display and separate regular-job salary filters still need implementation.

### Multiple category selection

Open `/categories` to edit a temporary draft of your current selection. You can select subcategories from different groups or toggle a whole group at once.

- Green buttons: the item or whole group is selected.
- Blue group buttons: some of the group's subcategories are selected.
- Default buttons: nothing is selected.
- **Save selection** applies the draft to searches and daily alerts.
- **Cancel** discards the draft and keeps the saved filters.

Choose at least one subcategory before saving. Matching jobs can belong to any selected category; they do not need to match every selection.

Opening another category menu invalidates the previous one. Drafts are temporary and are lost if the bot restarts; saved selections remain in Supabase. Button colors depend on Telegram client support, while category names remain Slovenian in both interface languages.

### Differences between sources

The sources use different category catalogues and geographic boundaries. Mjob and MojeDelo use mappings from the bot's saved filter choices.

- Category and location matches are approximate.
- Unsupported filter selections produce a warning for the affected source, while other successful source results are retained.
- Mjob supports curated subcategory mappings. Unsupported individual categories produce a warning, and whole groups include their mapped Mjob subcategories.
- Some Mjob region mappings use town IDs and can miss adverts labelled only with a broad region.
- Mjob pay ranges match when they overlap the selected student pay range.
- Student listings with unspecified pay are retained.
- The same vacancy published on multiple websites may appear more than once. History is tracked separately for each user, source, and job ID.

MojeDelo currently supports eight whole category groups, using broad mappings.

- računalništvo in programiranje
- gostinstvo in turizem
- administrativna dela
- oblikovanje
- zdravstvo in farmacija
- prodaja
- poučevanje
- trženje in anketiranje

Selecting a whole supported group includes its saved child codes. Individual subcategories and the other seven groups produce an unsupported-filter warning. MojeDelo's broader categories can include roles beyond the corresponding student-job label.

The `/location` command uses a shared catalogue of 12 Slovenian regions. Each source converts the saved region code into its own search filters. `/settings` displays the readable region name.

Regional coverage is approximate because the websites use different geographic groupings. Jugovzhodna Slovenija maps to Dolenjska on e-Študentski Servis, to Dolenjska, Bela krajina, and Kočevsko Ribniška on Mjob, and to MojeDelo's Jugovzhodna region ID.

Existing saved locations are preserved until the user chooses a new region. Older narrow choices such as Obala and Ljubljana remain supported by the student-source adapters but are unsupported by MojeDelo. Users can select a shared region or `/location all` to use compatible filters across all three sources.

MojeDelo applies its own region tags, so results may show remote work, several locations, or a displayed town outside the chosen region. The scraper paginates results, deduplicates job IDs, and builds public advert links from the title and ID. Additional link edge cases still need checking.

## How to use

Open the bot in a private Telegram chat and send `/start`.

Use `/help` for guidance on job types, sources, filters, and daily alerts. Help follows your saved language and is available from the command menu and welcome message.

Choose your language with `/language`, your websites with `/source`, and your job types with `/jobtype`. Set your filters, then use `/jobs` for an immediate search or `/subscribe` for daily alerts.

To try regular jobs, choose **MojeDelo only** in `/source` and **Regular jobs** in `/jobtype`. Start with `/location all` and the whole **računalništvo in programiranje** category. To include the student sources as well, choose **All sources** and **Student and regular jobs**.

On initial subscription setup, current matching listings are recorded without being sent. Later checks send newly found listings. Re-subscribing preserves existing history.

When a newly active source has no history marker for that user, its first successful setup or scheduled check records the current matching listings as a baseline. Later checks send unseen listings. Changing search filters can make older adverts newly eligible if they were never recorded for that user and source.

## Language support

Choose English or Slovenian with `/language`. The preference is saved per user and defaults to English.

The interface includes translated welcome and settings messages, job-search messages and listing labels, source selection, category navigation, filter validation and confirmations, subscription messages, access instructions, and daily-alert messages.

Job content, company names, category names, and location values stay in their original language. Commands such as `/jobs` stay the same in both languages. MojeDelo's normalized pay text currently uses `bruto` for a supplied gross hourly rate and `Not specified` when that field is absent.

### Command menu

Send `/start` to set up the command menu for your private chat. Open the Menu button beside the message field, or type `/` to see command suggestions. Appearance depends on the Telegram client.

Changing `/language` also updates your command descriptions. Selecting commands requiring arguments, such as `/minpay`, displays usage guidance.

Existing users can send `/start` once to initialize their menu. Telegram language detection and API-generated translations are not implemented.

## Project structure

```text
telegram-bot/
├── .github/workflows/daily-jobs.yml
├── data/                         # Legacy files and announcement delivery log; ignored by Git
├── src/
│   ├── bot.py                    # Startup, commands, and job sending
│   ├── daily_jobs.py             # Standalone daily runner with startup retries
│   ├── access.py                 # Registration and private-chat checks
│   ├── job_search.py             # Searches selected sources
│   ├── location_catalogue.py     # Shared Slovenian region names
│   ├── scheduling.py             # Timezone-aware due-date calculation
│   ├── webhook_server.py         # Telegram webhook and health endpoint
│   ├── handlers/
│   │   ├── category_handlers.py
│   │   ├── command_menu.py
│   │   ├── filter_handlers.py
│   │   ├── help_handlers.py
│   │   ├── job_type_handlers.py
│   │   ├── language_handlers.py
│   │   ├── schedule_handlers.py
│   │   └── source_handlers.py
│   ├── storage/
│   │   ├── database.py
│   │   ├── filter_storage.py
│   │   ├── history_storage.py
│   │   ├── language_storage.py
│   │   ├── schedule_storage.py
│   │   ├── subscription_storage.py
│   │   └── user_storage.py
│   ├── sources/
│   │   ├── studentski/
│   │   │   ├── scraper.py
│   │   │   ├── categories.py
│   │   │   └── locations.py
│   │   ├── mjob/
│   │   │   ├── mjob_scraper.py
│   │   │   ├── mjob_categories.py
│   │   │   └── mjob_locations.py
│   │   └── mojedelo/
│   │       ├── mojedelo_scraper.py
│   │       ├── mojedelo_categories.py
│   │       └── mojedelo_locations.py
│   ├── localization/
│   │   └── translations.py
│   ├── scripts/                  # Announcements, catalogue refresh, and migrations
│   │   ├── announce_update.py
│   │   ├── add_user.py
│   │   ├── extract_categories.py
│   │   ├── migrate_filters.py
│   │   └── migrate_history.py
│   └── tests/                    # Local checks, mocked tests, and manual integration checks
│       ├── test_alert_time.py
│       ├── test_scheduling.py
│       ├── test_scheduled_alerts.py
│       ├── test_category_selection.py
│       ├── test_daily_jobs.py
│       ├── test_database.py
│       ├── test_help.py
│       ├── test_job_search_mjob.py
│       ├── test_job_types.py
│       ├── test_language.py
│       ├── test_location_handlers.py
│       ├── test_mjob_locations.py
│       ├── test_mojedelo_locations.py
│       ├── test_studentski_locations.py
│       └── test_translations.py
├── .env                          # Local credentials; ignored by Git
├── .gitignore
├── requirements.txt
└── README.md
```
## Setup

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```text
TELEGRAM_BOT_TOKEN=your_token
SUPABASE_URL=your_project_url
SUPABASE_SECRET_KEY=your_secret_key
```

Legacy setup scripts may also require `OWNER_USER_ID` and `TELEGRAM_CHAT_ID`. Announcement test mode uses `OWNER_USER_ID` to identify the test recipient. Normal user registration happens through `/start`.

Supabase requires these tables:

- `bot_users` — user IDs, chat IDs, saved language, subscription status, preferred alert time/timezone, and legacy initial setup flag
- `user_filters` — each user's saved filters, selected sources, and job types (`student` by default)
- `seen_jobs` — history identified by user, source, and job ID
- `user_source_state` — per-user source initialization markers
- `daily_alert_runs` — reservations, completion records, and a `warning_claimed` boolean per user and local date

Scheduling also requires the `claim_daily_alert(bigint, date)` database function. Grant its execution only to the backend service role, with the required table permissions. The `warning_claimed` column must be non-null with a default of `false`, and its value must be preserved when a failed check is claimed again.

The `user_filters` constraints must allow nonempty selections from `studentski-servis`, `mjob`, and `mojedelo` in `sources`, and from `student` and `regular` in `job_types`. Existing defaults keep new users on the student sources.

Enable Row Level Security and grant the backend service role the permissions required by the storage functions.

Keep `.env`, secret keys, and files containing personal data out of Git. The Supabase secret key is for backend use only.

## Run locally

Start the interactive bot:

```bash
python src/bot.py
```

Without a hosted webhook URL, the bot uses polling.

Do not run local polling alongside the hosted bot. Local polling can remove the Telegram webhook; restart or redeploy the hosted service afterward to restore it.

Run one real alert check:

```bash
python src/daily_jobs.py
```

This checks enabled subscriptions and processes only users whose chosen time has arrived and whose daily check can be claimed. It can send real Telegram messages. It does not force another check for users already completed today.

## Render hosting

The interactive bot runs as a Render web service.

- Build command: `pip install -r requirements.txt`
- Start command: `python src/bot.py`

Configure these environment variables:

- `TELEGRAM_BOT_TOKEN`
- `SUPABASE_URL`
- `SUPABASE_SECRET_KEY`
- `WEBHOOK_SECRET` — a private random value

Render provides `RENDER_EXTERNAL_URL` and `PORT`. The bot uses them to start its webhook server. `WEBHOOK_URL` is also supported as an alternative public address.

The free service sleeps after inactivity, so the first reply may be delayed while it starts again. Persistent data stays in Supabase.

Your computer does not need to remain on.

The server exposes a public GET `/health` endpoint that returns `OK`. A separate cron-job.org job visits it every 10 minutes to help prevent idle sleep. This check does not query Supabase, fetch listings, or trigger the daily-alert workflow. Free-service limits and restarts still apply.

## Daily alerts

cron-job.org triggers the GitHub Actions workflow **every 15 minutes**, at minutes **00, 15, 30, and 45**. Each run checks who is due; it does not send every subscriber a message every 15 minutes.

### Choose an alert time

```text
/alerttime          Show the current time and timezone
/alerttime 9        Save 09:00
/alerttime 18:30    Save 18:30
```

Hours must be 0–23 and minutes 0–59. `/settings` also displays the saved schedule.

- The default is **12:00 Europe/Ljubljana**.
- The timezone is stored per user but currently fixed to **Europe/Ljubljana** in the interface. Summer/winter time is handled using that timezone.
- `/resetfilters` resets search preferences, not alert time.
- Changing alert time does not enable alerts; use `/subscribe`.
- Changing the time after today's successful check does not trigger a second check that day.

A preference of 18:30 becomes eligible on the 18:30 check. A preference of 18:31 becomes eligible on the next available check, normally 18:45. GitHub startup, queuing, and fetching jobs can delay delivery further; the selected minute is not an exact delivery guarantee.

### How a scheduled check works

1. Load enabled subscriptions with their preferred times and timezones.
2. Convert the current time into each user's timezone and skip users whose time has not arrived.
3. Atomically claim the user's check for their local calendar date in Supabase.
4. Skip completed checks and checks currently reserved by another runner.
5. Select sources compatible with the user's job types, initialize any missing source history, and send unseen matches.
6. Record successfully sent listings in job history.
7. Mark the daily check completed only when the sender reports success.

If all checks succeed, no baseline was created, and no unseen listings are found, the bot sends a confirmation in the saved language. A completed daily check also includes a successful no-new-jobs result.

Failed checks are not marked completed. Their reservations expire after **30 minutes**, allowing a later run to retry. Per-job history helps skip listings already recorded as sent. This is not an exactly-once delivery guarantee: a crash between sending a Telegram message and saving its history can still cause a duplicate on retry. Reservations also expire after 30 minutes even if a process is still running; long-running checks require further monitoring.

Late runs can catch users whose time has already passed on the current local date. Historical missed days are not replayed. Users with future alert times are skipped without scraping jobs.

Mjob retries temporary connection failures, timeouts, and HTTP 500/502/503/504 responses on the same page. It makes up to three attempts, waiting 2 seconds and then 4 seconds before retrying. Other HTTP failures follow the normal error path.

A failed daily check can claim one Telegram failure warning per user and local date. Later retries continue in the background. The claim is recorded before the warning is sent, so a failed warning delivery can consume that day's warning attempt. An incompatible source/job-type selection uses the same warning limit.

The daily runner allows 20 seconds to connect to Telegram and a 30-second read timeout. Telegram startup retries network failures up to three times, waiting 2 seconds and then 4 seconds between attempts. Per-user failures are logged and can leave the workflow marked successful, so inspect the logs when investigating missing alerts.


Configure these repository secrets:

- `TELEGRAM_BOT_TOKEN`
- `SUPABASE_URL`
- `SUPABASE_SECRET_KEY`

Keep `OWNER_USER_ID` configured if the workflow or remaining legacy code references it.

For a manual scheduler check, select **Actions → Daily job alerts → Run workflow**. It uses the same due-time and completion rules as automatic runs. Use `/jobs` for an immediate search regardless of the daily schedule.

`/unsubscribe` pauses that user's daily job alerts. Render handles interactive commands independently of the GitHub runner, so your computer can stay off.

## Update announcements

Feature announcements are sent manually with `src/scripts/announce_update.py`, using each registered user's saved language. They are separate from job-alert subscriptions; `/unsubscribe` currently pauses job alerts only. A separate announcement opt-out is planned.

For each update:

1. Set a new `ANNOUNCEMENT_ID` and write the English and Slovenian entries in `MESSAGES`.
2. Set the script's main block to `asyncio.run(send_test_announcements())` and run it to send only to the configured owner.
3. After checking the message, change the main block to `asyncio.run(send_announcement_to_users())` to broadcast.

Run the script as a module from the repository root in PowerShell:

```powershell
Push-Location .\src
python -m scripts.announce_update
Pop-Location
```

Check the main block before running: it controls whether this is a test or a real broadcast. Running the file directly with the editor's Run button does not use the same module import path.

Successful broadcasts are recorded per announcement and user in `data/announcement-history.json`. Keep this file private and preserve it between runs. Rerunning the same announcement ID skips recorded deliveries; failed deliveries can be retried. Test messages are not recorded as broadcast deliveries.

Tracking is local, so run broadcasts from one computer and one process at a time. A crash between sending and recording can still result in a duplicate on retry. Committing or deploying the script does not run it automatically. Admin commands and shared database delivery tracking are not implemented yet.

## Testing status

Verified:

- Hosted student-job searches from e-Študentski Servis and Mjob
- Hosted MojeDelo regular-job search and Telegram listing delivery
- MojeDelo pagination and ID deduplication
- MojeDelo IT and design selections returning the union of separate category searches
- MojeDelo region filtering, including a coastal search matching the website's result count
- Permanent and fixed-term MojeDelo filtering included in the live test request
- Local checks for gross hourly pay display and missing-pay fallback
- Local checks for supported whole category groups, shared IDs, and unsupported selections
- Hosted MojeDelo subscription setup confirming history preparation and enabled alerts
- Hosted Regular and Both job-type choices
- Hosted source selection including MojeDelo and All sources
- Hosted settings showing MojeDelo as the active source for regular-only searches
- Hosted settings showing all three sources and student pay limits when Both and All sources are selected
- Local English and Slovenian settings checks across job types, selected sources, and incompatible combinations
- Simulated source routing, partial source failures, subscription setup, initial history, unseen MojeDelo delivery, and quiet retries
- Mjob baseline initialization and subsequent history checks
- Existing-user unsubscribe and re-subscribe
- Manual GitHub Actions alert runs and automatic delivery at a user-selected time
- A second manual daily check skipping a user already completed that day
- English/Slovenian language storage, switching, welcome messages, and settings
- Slovenian subscription confirmations and translated listing labels
- Main imports and database connection after the folder reorganization
- A second person successfully using the bot
- Changing one user's filters leaving another user's settings unchanged
- Category menu selection indicators and round-trip checks for mixed selections
- Command menu descriptions updating after language changes
- Translation checks for duplicate/missing keys and placeholder consistency
- Alert-time parsing and timezone-aware winter, summer, and local-date calculations
- Mocked scheduler handling of early users, unavailable claims, successful checks, and failed checks
- Database reservation checks for duplicate claims and completed checks
- Simulated Mjob request retries, exhausted retries, and preserved 404 handling
- Simulated daily warning suppression across retries
- Mocked `/help` responses in English and Slovenian, including the registration guard
- Automatic scheduled MojeDelo alerts delivered successfully
- Mocked Telegram startup retries, exhausted retries, and immediate failure for invalid requests or tokens
- Local checks for shared region conversion across all three sources and compatibility with supported legacy selections
- Mocked `/location` and location display in `/settings`, including English, Slovenian, invalid input, and access checks
- Hosted `/location`, `/settings`, and `/jobs` after switching to shared region choices


Still to verify:

- New MojeDelo listing delivery after its initial history has been recorded
- Complete first-time subscription setup with a second person
- Separate job history between users
- Additional category and location mappings, including unsupported combinations
- Generated advert links across more title formats
- Recovery from prolonged source failures and checks exceeding their reservation
- Hosted failure-warning suppression across separate workflow runs
- Remaining daily-alert variants and source-failure messages in both languages
- Expired category-menu edge cases
- Remaining migration scripts and manual tests after their move
- Refreshed command menu containing all current commands after `/start`

## Planned

- Review geographic coverage of region mappings and guide users with unsupported legacy location choices
- Expand category mappings and simplify category selection across source catalogues
- Improve guidance for unsupported source filters
- Add monthly salary display and separate regular-job salary filters when suitable data is available
- Improve handling of long-running checks and reservation expiry
- Complete remaining multi-user, language, and error-path testing
- Detect the initial language from Telegram while preserving manual overrides
- Consider generating translations once through an API for additional languages
- Add an admin announcement interface, separate announcement opt-out, and shared delivery tracking
- Add user-selectable timezones
- Add more regular-job sources

## Contributing

Have a suggestion or spotted something broken? Feel free to open an issue or send a pull request.
