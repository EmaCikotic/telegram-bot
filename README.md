# Telegram Job Bot

A Python Telegram bot that finds student jobs on e-Študentski Servis and Mjob. Each user has their own filters, subscription, and job history. The default search targets IT jobs.

## Features

- `/start` — register and create default filters
- `/jobs` — search both job sources using saved filters
- `/subscribe` — enable daily alerts
- `/unsubscribe` — pause alerts without losing history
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

Set your filters, then use `/jobs` for an immediate search or `/subscribe` for daily alerts.

On initial subscription setup, current matching listings are recorded without being sent. Later checks send newly found listings. Re-subscribing preserves existing history.

When a new source is introduced, its first successful check creates a separate starting history for each user.

## Project structure

```text
telegram-bot/
├── .github/
│   └── workflows/
│       └── daily-jobs.yml       # Daily alert workflow
├── data/                       # Legacy files and migration inputs; ignored by Git
├── src/
│   ├── bot.py                  # Startup, commands, subscriptions, and sending
│   ├── access.py               # Private-chat and registration checks
│   ├── user_storage.py         # User registration and default filters
│   ├── database.py             # Supabase connection
│   ├── categories.py           # Original Slovenian category catalogue
│   ├── category_handlers.py    # Category buttons and selection
│   ├── filter_handlers.py      # Settings and filter commands
│   ├── filter_storage.py       # Database filters and legacy migration reader
│   ├── subscription_storage.py # Subscription status
│   ├── history_storage.py      # Job history and source initialization
│   ├── locations.py            # Location options
│   ├── job_search.py           # Searches and combines both sources
│   ├── scraper.py              # e-Študentski Servis scraper
│   ├── mjob_scraper.py         # Mjob fetching, normalization, and pay filtering
│   ├── mjob_categories.py      # Mjob category mappings
│   ├── mjob_locations.py       # Mjob location mappings
│   ├── daily_jobs.py           # Standalone daily runner
│   ├── extract_categories.py   # Refresh the original category catalogue
│   ├── add_user.py             # Legacy user setup script
│   ├── migrate_filters.py      # Import legacy filters
│   └── migrate_history.py      # Import legacy job history
├── .env                        # Local credentials; ignored by Git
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

- `bot_users` — user IDs, chat IDs, subscription status, and initial setup flag
- `user_filters` — each user's saved filters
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
2. Searches both sources using each user's saved filters.
3. Initializes Mjob history if needed.
4. Sends unseen matching listings.
5. Records successfully sent listings in Supabase.

A source failure is logged without discarding the other source's results. If all checks succeed and no unseen listings are found, the bot sends a confirmation.

Configure these repository secrets:

- `TELEGRAM_BOT_TOKEN`
- `SUPABASE_URL`
- `SUPABASE_SECRET_KEY`

Keep `OWNER_USER_ID` configured if your workflow or remaining legacy code still references it.

For a manual check, select **Actions → Daily job alerts → Run workflow**.

`/unsubscribe` pauses that user's daily alerts, including runs through GitHub Actions. Render handles interactive commands independently of the daily workflow.

## Testing status

Verified:

- Hosted commands and searches returning both sources
- Mjob baseline initialization and subsequent history checks
- Existing-user unsubscribe and re-subscribe
- Manual GitHub Actions alert run

Still to verify:

- Registration and complete subscription setup with a second person
- Isolation of settings and history between users
- Category and location mapping accuracy across more selections

## Planned

- Complete multi-user testing
- Refine source mappings based on actual results
- Consider regular-job sources such as Zavod, MojeDelo, and Adecco
- Multi language support
- Choose more than one category when filtering
- Notify users when there are updates
- Update interface for category choice so it maches the categories from the sites
- Let the user change the time of daily alerts
