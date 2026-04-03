# ai-trending-tracker

> AI industry trending tracker — automated monitoring of AI news from Twitter/X.

## What It Does

Automatically tracks AI industry hotspots from Twitter/X using multiple methods (Twitter API, Browser Use, Web Scraping). Generates daily reports summarizing key developments, paper releases, product launches, and industry shifts.

## Structure

```
├── skills/
│   ├── twitter/         # Twitter/X tracking skills
│   │   ├── fetch_trending.py    # Browser Use — scrape AI trending topics
│   │   └── search_ai_topics.py  # Search and organize AI discussions
│   └── common/          # Shared utilities
├── reports/             # Daily reports (YYYY-MM-DD.md)
└── README.md
```

## Usage

```bash
# Fetch today's AI trending topics
python skills/twitter/fetch_trending.py

# Search specific topics
python skills/twitter/search_ai_topics.py --query "AI agent"
```

## Reports

Daily reports are saved to `reports/` as `YYYY-MM-DD.md`, covering:
- Trending AI topics and discussions
- Notable paper releases
- Product launches and updates
- Industry commentary from key voices

## License

MIT
