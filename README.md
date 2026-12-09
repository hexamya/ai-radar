# AI Radar

Automated AI intelligence archive tracking lab announcements, software releases, emerging open-source projects and research papers.

- [Latest discoveries](LATEST.md)
- [Historical archive](data/archive.json)
- [Configured sources](sources.json)

## Automation

GitHub Actions runs every five minutes, on relevant pushes and on manual dispatch. The standard-library Python collector stores source titles, short descriptions, image URLs, publication dates, links and discovery timestamps. It deduplicates normalized URLs and commits updates only when data changes.

## Telegram setup

1. Create a bot in Telegram using @BotFather.
2. Add the bot as an administrator of your destination channel with permission to post messages.
3. Under repository Settings > Secrets and variables > Actions, create two repository secrets: TELEGRAM_BOT_TOKEN (bot token) and TELEGRAM_CHAT_ID (public @channel_username or private numeric -100... channel ID).
4. Open Actions > AI Radar > Run workflow.

Telegram sends source-linked headlines from news and software-release feeds, with English labels, source headlines and short descriptions. Feed media and publisher Open Graph metadata supply images where available; Telegram sends photos with captions and falls back to text when a photo is rejected. Existing archive entries are enriched without resending previously delivered IDs. Research and GitHub discovery are archive-only. Up to 15 recent unsent items (last 48 hours) are sent per run. Previously sent URL IDs are retained in data/telegram_sent.json; neither secret is stored in the repository. Missing secrets skip delivery. Failed delivery is retried in later runs while items remain fresh; an interruption between sending and persisting the checkpoint can cause duplicates. Different URLs about the same event are not merged. Never print tokens in logs or commit credentials.

## Local development

Python 3.10+; internet access for collection.

    python -m unittest discover -s tests -v
    python radar.py

Run python notify.py with the environment variables configured only if you intend to send real channel messages.

## Caveats

Sources may fail or change; successful feeds are retained and all-source failure fails collection. GitHub discovery and research coverage are samples. No paid API or VPS is required. GitHub schedules can be delayed or disabled after inactivity. No automatic translation or AI summarization is included. This project is not affiliated with listed sources.

