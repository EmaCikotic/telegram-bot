# Telegram Job Bot

A Python Telegram bot that finds student jobs on e-Študentski Servis and Mjob. Each user has their own filters, subscription, and job history. The default search targets IT jobs.

## Features

- `/start` — register and create default filters
- `/jobs` — search selected job sources using saved filters
- `/subscribe` — enable daily alerts
- `/unsubscribe` — pause alerts without losing history
- `/source` — choose e-Študentski Servis, Mjob, or both
- `/language` — choose English or Slovenian
- Saved source and language preferences for each user
- Telegram command menu with English and Slovenian descriptions
- Editable net hourly pay, location, and category filters
- Personal settings and history stored in Supabase
- Daily alerts skip previously recorded listings
- Private-chat access for registered users
- Interactive bot hosted on Render

## Search filters

- `/settings` — show current filters
- `/minpay 10` — set minimum net hourly pay
- `/maxpay 20` — set maximum net hourly pay
- `/location obala` — choose an area
- `/location all` — search all locations
- `/categories` — choose a category or subcategory using Slovenian buttons
- `/resetfilters` — restore defaults

Filters are saved separately for each user and used by both `/jobs` and daily alerts.

Category selection replaces the previous selection. Users can select one whole group or one subcategory at a time.

### Differences between sources

The sources use different category catalogues and geographic boundaries. Mjob uses curated mappings from the bot's existing filter options.

- Category and location matches are approximate.
- Unsupported individual Mjob categories are reported rather than searched without restrictions.
- Whole categories include their mapped Mjob subcategories.
- Town-based location filters can miss adverts labelled only with a broad region.
- Mjob pay ranges match when they overlap the selected range.
- Listings with unspecified pay are retained.
- The same vacancy published on both services may appear twice.

## How to use

Open the bot in a private Telegram chat and send `/start`.

Choose your language with `/language` and your job sources with `/source`. Set your filters, then use `/jobs` for an immediate search or `/subscribe` for daily alerts.

On initial subscription setup, current matching listings are recorded without being sent. Later checks send newly found listings. Re-subscribing preserves existing history.

When a new source is introduced, its first successful check creates a separate starting history for each user.

## Language support

Choose English or Slovenian with `/language`. The preference is saved per user and defaults to English.

The interface includes translated welcome and settings messages, job-search messages and listing labels, source selection, category navigation, filter validation and confirmations, subscription messages, access instructions, and daily-alert messages.

Job content, company names, category names, and location values stay in their original language. Commands such as `/jobs` stay the same in both languages.

### Command menu

Send `/start` to set up the command menu for your private chat. Open the Menu button beside the message field, or type `/` to see command suggestions. Appearance depends on the Telegram client.

Changing `/language` also updates your command descriptions. Selecting commands requiring arguments, such as `/minpay`, displays usage guidance.

Existing users can send `/start` once to initialize their menu. Telegram language detection and API-generated translations are not implemented.

## Project structure

```text
telegram-bot/
├── .github/workflows/daily-jobs.yml
├── data/                         # Legacy files and migration inputs; ignored by Git
├── src/
│   ├── bot.py                    # Startup, commands, and job sending
│   ├── daily_jobs.py             # Standalone daily runner
│   ├── access.py                 # Registration and private-chat checks
│   ├── job_search.py             # Searches selected sources
│   ├── handlers/
│   │   ├── command_menu.py
│   │   ├── category_handlers.py
│   │   ├── filter_handlers.py
│   │   ├── language_handlers.py
│   │   └── source_handlers.py
│   ├── storage/
│   │   ├── database.py
│   │   ├── filter_storage.py
│   │   ├── history_storage.py
│   │   ├── language_storage.py
│   │   ├── subscription_storage.py
│   │   └── user_storage.py
│   ├── sources/
│   │   ├── studentski/
│   │   │   ├── scraper.py
│   │   │   ├── categories.py
│   │   │   └── locations.py
│   │   └── mjob/
│   │       ├── mjob_scraper.py
│   │       ├── mjob_categories.py
│   │       └── mjob_locations.py
│   ├── localization/
│   │   └── translations.py
│   ├── scripts/                  # Catalogue refresh and legacy migrations
│   │   ├── add_user.py
│   │   ├── extract_categories.py
│   │   ├── migrate_filters.py
│   │   └── migrate_history.py
│   └── tests/                    # Manual connection, search, and language checks
│       ├── test_database.py
│       ├── test_job_search_mjob.py
│       ├── test_language.py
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

Legacy setup scripts may also require `OWNER_USER_ID` and `TELEGRAM_CHAT_ID`. Normal user registration happens through `/start`.

Supabase requires these tables:

- `bot_users` — user IDs, chat IDs, saved language, subscription status, and legacy initial setup flag
- `user_filters` — each user's saved filters and source selection
- `seen_jobs` — history identified by user, source, and job ID
- `user_source_state` — per-user source initialization markers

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

This checks all enabled subscriptions and can send Telegram messages. Avoid overlapping it with the scheduled run.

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

## Daily alerts

cron-job.org triggers the GitHub Actions workflow daily at **12:00 Europe/Ljubljana**.

Each run:

1. Loads enabled subscriptions.
2. Searches each user's selected sources using their saved filters.
3. Initializes history for selected sources that have not been initialized yet.
4. Sends unseen matching listings.
5. Records successfully sent listings in Supabase.

A source failure is logged without discarding the other source's results. If all checks succeed, no baseline was created, and no unseen listings are found, the bot sends a confirmation in the saved language.

Configure these repository secrets:

- `TELEGRAM_BOT_TOKEN`
- `SUPABASE_URL`
- `SUPABASE_SECRET_KEY`

Keep `OWNER_USER_ID` configured if your workflow or remaining legacy code still references it.

For a manual check, select **Actions → Daily job alerts → Run workflow**.

`/unsubscribe` pauses that user's daily alerts, including runs through GitHub Actions. Render handles interactive commands independently of the daily workflow.

## Testing status

Verified:

- Hosted searches returning both sources
- Source-selection search tests and hosted source selection
- Mjob baseline initialization and subsequent history checks
- Existing-user unsubscribe and re-subscribe
- Manual GitHub Actions alert run
- English/Slovenian language storage and switching
- Welcome and settings messages in both languages
- Slovenian subscription confirmations and translated job delivery
- Main imports and database connection after the folder reorganization
- Hosted commands after the folder reorganization
- A second person has successfully used the bot
- Slovenian source-selection buttons and confirmation
- English category prompt and translated filter usage messages
- Slovenian daily no-new-jobs message
- Command menu and description changes after switching language
- Static translation checks for duplicate/missing keys and placeholders

Still to verify:

- Complete first-time subscription setup with a second person
- Isolation of settings and history between users
- Category and location mapping accuracy across more selections
- Remaining daily-alert variants and source-failure messages in both languages
- Remaining migration scripts and manual tests after their move


## Planned

- Complete remaining language and error-path testing
- Detect the initial language from Telegram, preserving manual overrides
- Consider generating translations once through an API for additional languages
- Add admin-controlled, localized update announcements with an opt-out
- Allow multiple category selection
- Let users choose their daily alert time and timezone
- Complete multi-user testing and refine source mappings
- Improve category selection across the different source catalogues
- Consider regular-job sources such as Zavod, MojeDelo, and Adecco
