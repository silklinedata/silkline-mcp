"""One keyword on Xiaohongshu, Douyin and Weibo side by side: how many posts, their median likes, the top post.

    export SILKLINE_API_KEY=slk_...
    python3 examples/compare_platforms.py 瑞幸 --per-platform 20 --out luckin.csv

One search call per platform (each charged per record; the total is printed), a table on the screen and every
record in one CSV with a platform column. Standard library only.
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import statistics
import sys
import urllib.error
import urllib.request

API = os.environ.get("SILKLINE_API_BASE", "https://api.silklinedata.com")
# endpoint, then the fields for: id, text, likes, link
PLATFORMS = {
    "Xiaohongshu": ("xiaohongshu/search", "noteId", "title", "likes", "url"),
    "Douyin": ("douyin/search", "awemeId", "description", "likeCount", "url"),
    "Weibo": ("weibo/search", "postId", "text", "likes", "url"),
}


def search(endpoint: str, keyword: str, limit: int) -> tuple[list[dict], float, str | None]:
    """The records, what the call was charged, and the error if it failed (the other platforms go on)."""
    body = json.dumps({"keyword": keyword, "limit": limit}).encode()
    headers = {"Authorization": f"Bearer {os.environ['SILKLINE_API_KEY']}", "Content-Type": "application/json", "User-Agent": "silkline-example"}
    try:
        with urllib.request.urlopen(urllib.request.Request(f"{API}/v1/{endpoint}", data=body, headers=headers), timeout=120) as r:
            answer = json.load(r)
        return answer["data"], float(answer["meta"]["charged_usd"]), None
    except urllib.error.HTTPError as e:
        error = json.load(e).get("error", {})
        return [], 0.0, f"{error.get('code')}: {error.get('message')}"


def number(value: object) -> int:
    try:
        return int(value)  # type: ignore[arg-type]
    except (TypeError, ValueError):
        return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("keyword", help="in Chinese for these platforms, for example 瑞幸")
    ap.add_argument("--per-platform", type=int, default=20)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    rows, total = [], 0.0
    print(f"| Platform | Posts | Median likes | Top post | Likes |\n|---|---|---|---|---|")
    for name, (endpoint, id_field, text_field, likes_field, link_field) in PLATFORMS.items():
        records, charged, error = search(endpoint, a.keyword, a.per_platform)
        total += charged
        if error:
            print(f"| {name} | failed: {error} | | | |")
            continue
        likes = [number(r.get(likes_field)) for r in records]
        top = max(records, key=lambda r: number(r.get(likes_field)), default={})
        text = " ".join(str(top.get(text_field) or "").split())[:40]
        print(f"| {name} | {len(records)} | {statistics.median(likes) if likes else 0:g} | {text} | {number(top.get(likes_field))} |")
        rows += [{"platform": name, "id": r.get(id_field), "text": " ".join(str(r.get(text_field) or "").split()), "likes": number(r.get(likes_field)), "link": r.get(link_field)} for r in records]

    with open(a.out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["platform", "id", "text", "likes", "link"])
        w.writeheader()
        w.writerows(rows)
    print(f"\n{len(rows)} posts to {a.out}; charged {total:.4f} USD")
    return 0


if __name__ == "__main__":
    sys.exit(main())
