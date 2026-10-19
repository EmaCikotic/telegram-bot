# Telegram Job Bot

A personal Python bot that finds student jobs on e-Študentski Servis and sends them through Telegram. The default search targets IT jobs.

## Features

- `/start` — check that the bot works
- `/jobs` — fetch matching jobs across result pages
- `/subscribe` — enable daily alerts
- `/unsubscribe` — pause alerts without losing history
- Editable pay, location, and category filters
- Shared settings, subscriptions, and job history stored in Supabase
- Daily alerts skip previously recorded listings
- Commands restricted to the owner

## Search filters

- `/settings` — show current filters
- `/minpay 10` — set minimum net hourly pay
- `/maxpay 20` — set maximum net hourly pay
- `/location obala` — choose an area
- `/location all` — search all locations
- `/categories` — choose a category or subcategory using Slovenian buttons
- `/resetfilters` — restore defaults

Filters are saved in Supabase and used by both `/jobs` and daily alerts, including runs through GitHub Actions.

Category selection replaces the previous selection. You can choose one whole group or one subcategory at a time.

## Project structure

```text
telegram-bot/
├── .github/
│   └── workflows/
│       └── daily-jobs.yml      # GitHub Actions workflow
├── data/                      # Legacy files and migration inputs; ignored by Git
├── src/
│   ├── bot.py                 # Bot startup, subscriptions, and job sending
│   ├── access.py              # Owner checks
│   ├── categories.py          # Slovenian category catalogue
│   ├── category_handlers.py   # Category buttons and selection
│   ├── filter_handlers.py     # Settings and filter commands
│   ├── filter_storage.py      # Database filters and legacy migration reader
│   ├── subscription_storage.py # Database subscriptions
│   ├── history_storage.py     # Database job history
│   ├── database.py            # Supabase connection
│   ├── locations.py           # Location options
│   ├── scraper.py             # Search URL builder and job scraper
│   ├── daily_jobs.py          # Standalone daily runner
│   ├── extract_categories.py  # Refresh the category catalogue
│   ├── add_user.py            # Initial user setup
│   ├── migrate_filters.py     # Import legacy filters
│   └── migrate_history.py     # Import legacy job history
├── .env                       # Local credentials; ignored by Git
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
OWNER_USER_ID=your_user_id
SUPABASE_URL=your_project_url
SUPABASE_SECRET_KEY=your_secret_key
```

The initial user setup script also requires:

```text
TELEGRAM_CHAT_ID=your_chat_id
```

Supabase requires the `bot_users`, `user_filters`, and `seen_jobs` tables, with the appropriate permissions for the backend service role. The owner must have a user row and saved filters before using the bot.

Keep `.env`, secret keys, and files containing personal data out of Git.

## Run locally

Start the interactive bot:

```bash
python src/bot.py
```

Run one job-alert check:

```bash
python src/daily_jobs.py
```

The daily runner checks enabled subscriptions, loads each user's filters and history, and sends matching new listings. Successfully sent listings are recorded in Supabase.

If no new jobs are found, the bot sends a confirmation.

## Daily alerts

cron-job.org triggers the GitHub Actions workflow daily at **12:00 Europe/Ljubljana**. Automatic triggering and Telegram delivery have been tested successfully. Your computer can be off.

Configure these repository secrets on GitHub:

- `TELEGRAM_BOT_TOKEN`
- `OWNER_USER_ID`
- `SUPABASE_URL`
- `SUPABASE_SECRET_KEY`

For a manual check, select **Actions → Daily job alerts → Run workflow**.

Settings, subscription status, and job history are shared through Supabase. `/unsubscribe` also pauses alerts sent through GitHub Actions.

Telegram commands require `bot.py` to be running. The interactive bot is currently run locally.

## Planned

- Add more job sources
- Complete multi-user registration and access
- Host the interactive bot
- Finish testing and documentation