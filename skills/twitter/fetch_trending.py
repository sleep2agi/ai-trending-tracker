"""
Twitter AI Trending Fetcher

通过 Browser Use 或 API 方式抓取 Twitter 上的 AI 科技热点。
支持多种抓取策略：
1. Twitter/X 搜索页面抓取
2. Today's News 侧边栏
3. 关注的 AI KOL 最新推文
"""

import json
import os
from datetime import datetime, timezone


# AI 科技相关搜索关键词
AI_SEARCH_QUERIES = [
    "AI technology",
    "AI agent",
    "LLM",
    "Claude Code",
    "OpenAI",
    "GPT",
    "AI open source",
    "machine learning breakthrough",
]

# 值得关注的 AI KOL 列表
AI_KOLS = [
    "kaborosx",        # Andrej Karpathy
    "sama",            # Sam Altman
    "AnthropicAI",     # Anthropic
    "OpenAI",          # OpenAI
    "ylaboratory",     # Yann LeCun
    "GoogleDeepMind",  # Google DeepMind
    "sanbuphy",        # Sanbu (中文 AI 圈)
    "Gorden_Sun",      # Gorden Sun (中文 AI 圈)
    "berryxia",        # Berryxia.AI
]


def generate_report(trending_items: list[dict], date: str | None = None) -> str:
    """生成 Markdown 格式的热点报告"""
    if date is None:
        date = datetime.now(tz=timezone.utc).strftime("%Y-%m-%d")

    lines = [
        f"# AI Trending Report - {date}",
        "",
        "## Today's News",
        "",
    ]

    for item in trending_items:
        lines.append(f"### {item.get('title', 'Untitled')}")
        lines.append("")
        if item.get("author"):
            lines.append(f"- **Author**: @{item['author']}")
        if item.get("views"):
            lines.append(f"- **Views**: {item['views']}")
        if item.get("likes"):
            lines.append(f"- **Likes**: {item['likes']}")
        if item.get("summary"):
            lines.append(f"- **Summary**: {item['summary']}")
        if item.get("url"):
            lines.append(f"- **Link**: {item['url']}")
        lines.append("")

    return "\n".join(lines)


def save_report(content: str, date: str | None = None):
    """保存报告到 reports 目录"""
    if date is None:
        date = datetime.now(tz=timezone.utc).strftime("%Y-%m-%d")

    reports_dir = os.path.join(os.path.dirname(__file__), "..", "..", "reports")
    os.makedirs(reports_dir, exist_ok=True)

    filepath = os.path.join(reports_dir, f"{date}.md")
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"Report saved to {filepath}")
    return filepath


if __name__ == "__main__":
    # 示例：手动构建热点数据并生成报告
    sample_trending = [
        {
            "title": "Anthropic's Claude Mythos Leaked in Security Slip-Up",
            "author": "various",
            "views": "24.9K posts",
            "summary": "Claude Code source code leaked, revealing internal architecture",
        },
        {
            "title": "Alibaba Launches Qwen3.5-Omni Multimodal AI Model",
            "author": "various",
            "views": "6,163 posts",
            "summary": "Alibaba releases new multimodal AI model Qwen3.5-Omni",
        },
        {
            "title": "OpenAI open-sources full Codex CLI codebase on GitHub",
            "author": "various",
            "views": "646 posts",
            "summary": "OpenAI releases Codex CLI as open source",
        },
    ]

    report = generate_report(sample_trending)
    save_report(report)
    print(report)
