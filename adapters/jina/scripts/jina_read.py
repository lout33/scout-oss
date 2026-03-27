#!/usr/bin/env python3
"""Fetch any URL as clean markdown using Jina Reader."""

from __future__ import annotations

import os
import sys
import urllib.request

from dotenv import load_dotenv


load_dotenv(override=False)
JINA_KEY = os.getenv("JINA_API_KEY", "")


def fetch(url: str) -> str:
    jina_url = f"https://r.jina.ai/{url}"
    headers = {
        "User-Agent": "scout-oss/0.1",
        "Accept": "text/markdown, text/plain, */*",
        "X-Return-Format": "markdown",
        "X-Timeout": "20",
    }
    if JINA_KEY:
        headers["Authorization"] = f"Bearer {JINA_KEY}"
    req = urllib.request.Request(jina_url, headers=headers)
    with urllib.request.urlopen(req, timeout=25) as resp:
        return resp.read().decode("utf-8", errors="replace")


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: jina_read.py <url>", file=sys.stderr)
        return 1
    try:
        content = fetch(sys.argv[1])
        if len(content) > 6000:
            content = content[:6000] + "\n\n[... truncated ...]"
        print(content)
        return 0
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
