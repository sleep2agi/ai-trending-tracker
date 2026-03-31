# AI Trending Tracker

AI 科技行业热点追踪工具集。通过多种方式（Twitter API、Browser Use、Web Scraping 等）自动追踪 AI 行业动态。

## 目录结构

```
.
├── skills/              # 各类追踪 skills
│   ├── twitter/         # Twitter/X 相关 skills
│   └── common/          # 通用工具
├── reports/             # 生成的热点报告
└── README.md
```

## Skills

### Twitter 热点追踪

- `skills/twitter/fetch_trending.py` — 通过 Browser Use 抓取 Twitter AI 热点
- `skills/twitter/search_ai_topics.py` — 搜索 AI 相关话题并整理

## 使用方式

```bash
# 抓取当日 AI 热点
python skills/twitter/fetch_trending.py

# 搜索特定话题
python skills/twitter/search_ai_topics.py --query "AI agent"
```

## Reports

每日热点报告存放在 `reports/` 目录下，格式为 `reports/YYYY-MM-DD.md`。
