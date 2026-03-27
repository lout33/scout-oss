#!/usr/bin/env python3
"""Simple GitHub trending approximation using Search API."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys
import urllib.parse
import urllib.request


API = "https://api.github.com/search/repositories"


def period_to_date(period: str) -> str:
    now = dt.datetime.utcnow()
    if period == "day":
        start = now - dt.timedelta(days=1)
    elif period == "week":
        start = now - dt.timedelta(days=7)
    else:
        start = now - dt.timedelta(days=30)
    return start.strftime("%Y-%m-%d")


def fetch_json(url: str) -> dict:
    headers = {"User-Agent": "scout-oss/0.1", "Accept": "application/vnd.github+json"}
    token = os.getenv("GITHUB_TOKEN", "")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.loads(resp.read().decode("utf-8", errors="replace"))


def main() -> int:
    parser = argparse.ArgumentParser(description="GitHub trending adapter")
    parser.add_argument("-p", "--period", choices=["day", "week", "month"], default="day")
    parser.add_argument("-l", "--language")
    parser.add_argument("-n", type=int, default=15)
    args = parser.parse_args()

    query = f"created:>={period_to_date(args.period)}"
    if args.language:
        query += f" language:{args.language}"
    params = urllib.parse.urlencode({"q": query, "sort": "stars", "order": "desc", "per_page": args.n})
    data = fetch_json(f"{API}?{params}")
    for item in data.get("items", []):
        print(f"- {item.get('full_name')}")
        print(f"  stars={item.get('stargazers_count', 0)} | language={item.get('language') or 'unknown'} | updated={item.get('updated_at')}")
        print(f"  url={item.get('html_url')}")
        desc = item.get("description") or ""
        if desc:
            print(f"  desc={desc[:300]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
