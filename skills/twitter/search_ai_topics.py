"""
Twitter AI Topic Searcher

搜索 Twitter 上特定 AI 话题并整理结果。
可配合 Claude Code Browser Use 或 Twitter API 使用。

Usage:
    python search_ai_topics.py --query "AI agent"
    python search_ai_topics.py --query "LLM" --mode latest
"""

import argparse
from datetime import datetime, timezone


def build_search_url(query: str, mode: str = "top") -> str:
    """构建 Twitter 搜索 URL"""
    encoded_query = query.replace(" ", "%20")
    return f"https://x.com/search?q={encoded_query}&f={mode}"


def main():
    parser = argparse.ArgumentParser(description="Search AI topics on Twitter/X")
    parser.add_argument("--query", type=str, required=True, help="Search query")
    parser.add_argument(
        "--mode",
        type=str,
        default="top",
        choices=["top", "latest", "people", "media"],
        help="Search mode",
    )
    args = parser.parse_args()

    url = build_search_url(args.query, args.mode)
    print(f"Search URL: {url}")
    print(f"Query: {args.query}")
    print(f"Mode: {args.mode}")
    print(f"Time: {datetime.now(tz=timezone.utc).isoformat()}")
    print()
    print("To use with Claude Code Browser Use:")
    print(f'  Navigate to: {url}')
    print("  Then read page content and extract trending tweets.")


if __name__ == "__main__":
    main()
