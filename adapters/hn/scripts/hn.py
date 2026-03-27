#!/usr/bin/env python3
"""Simple Hacker News adapter using the Algolia API."""

from __future__ import annotations

import argparse
import json
import sys
import urllib.parse
import urllib.request


BASE = "https://hn.algolia.com/api/v1"


def fetch_json(url: str) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": "scout-oss/0.1"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8", errors="replace"))


def format_hit(hit: dict) -> str:
    title = hit.get("title") or hit.get("story_title") or "(untitled)"
    url = hit.get("url") or hit.get("story_url") or ""
    author = hit.get("author") or "unknown"
    points = hit.get("points") or 0
    comments = hit.get("num_comments") or 0
    item_id = hit.get("objectID") or ""
    created = hit.get("created_at") or ""
    hn_url = f"https://news.ycombinator.com/item?id={item_id}" if item_id else ""
    lines = [f"- {title}"]
    meta = f"  author={author} | points={points} | comments={comments} | created={created}"
    lines.append(meta)
    if url:
        lines.append(f"  url={url}")
    if hn_url:
        lines.append(f"  hn={hn_url}")
    return "\n".join(lines)


def cmd_front(n: int) -> int:
    data = fetch_json(f"{BASE}/search?tags=front_page&hitsPerPage={n}")
    for hit in data.get("hits", []):
        print(format_hit(hit))
    return 0


def cmd_search(query: str, n: int, points: int | None, date: bool) -> int:
    params = {"query": query, "hitsPerPage": str(n), "tags": "story"}
    if date:
        params["numericFilters"] = "created_at_i>0"
    url = f"{BASE}/search_by_date?{urllib.parse.urlencode(params)}" if date else f"{BASE}/search?{urllib.parse.urlencode(params)}"
    data = fetch_json(url)
    hits = data.get("hits", [])
    if points is not None:
        hits = [hit for hit in hits if (hit.get("points") or 0) >= points]
    for hit in hits[:n]:
        print(format_hit(hit))
    return 0


def cmd_item(item_id: str) -> int:
    data = fetch_json(f"{BASE}/items/{item_id}")
    title = data.get("title") or "(untitled)"
    url = data.get("url") or ""
    points = data.get("points") or 0
    author = data.get("author") or "unknown"
    print(f"# {title}")
    print(f"author={author} | points={points} | url={url}")
    children = data.get("children") or []
    if children:
        print("\n## Top comments")
    for child in children[:10]:
        text = (child.get("text") or "").replace("<p>", "\n").replace("</p>", "")
        text = text.replace("<i>", "").replace("</i>", "")
        text = text.replace("<a href=", "link=")
        print(f"- {child.get('author') or 'unknown'}: {text[:500]}")
    return 0


def cmd_show(n: int) -> int:
    data = fetch_json(f"{BASE}/search_by_date?tags=show_hn&hitsPerPage={n}")
    for hit in data.get("hits", []):
        print(format_hit(hit))
    return 0


def cmd_ask(n: int) -> int:
    data = fetch_json(f"{BASE}/search_by_date?tags=ask_hn&hitsPerPage={n}")
    for hit in data.get("hits", []):
        print(format_hit(hit))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Hacker News adapter")
    sub = parser.add_subparsers(dest="command", required=True)

    front = sub.add_parser("front")
    front.add_argument("-n", type=int, default=25)

    search = sub.add_parser("search")
    search.add_argument("query")
    search.add_argument("-n", type=int, default=10)
    search.add_argument("--points", type=int)
    search.add_argument("--date", action="store_true")

    item = sub.add_parser("item")
    item.add_argument("item_id")

    show = sub.add_parser("show")
    show.add_argument("-n", type=int, default=15)

    ask = sub.add_parser("ask")
    ask.add_argument("-n", type=int, default=10)

    args = parser.parse_args()
    if args.command == "front":
        return cmd_front(args.n)
    if args.command == "search":
        return cmd_search(args.query, args.n, args.points, args.date)
    if args.command == "item":
        return cmd_item(args.item_id)
    if args.command == "show":
        return cmd_show(args.n)
    if args.command == "ask":
        return cmd_ask(args.n)
    return 1


if __name__ == "__main__":
    sys.exit(main())
