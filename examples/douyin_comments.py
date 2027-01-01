"""Save the comments and replies under one public Douyin video to a CSV file.

    export SILKLINE_API_KEY=slk_...
    python3 examples/douyin_comments.py https://www.douyin.com/video/7652213670639231729 --limit 2000 --out comments.csv

It submits one job (up to 10,000 records, no cursor loop), waits for it, and writes each comment followed by its replies.
Running the same command again on the same day (UTC) picks up the same job instead of paying twice. Standard library only.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import sys
import time
import urllib.error
import urllib.request

API = os.environ.get("SILKLINE_API_BASE", "https://api.silklinedata.com")
COLUMNS = ("commentId", "parentCommentId", "createdAt", "likeCount", "replyCount", "isPinned", "text")


def call(method: str, path: str, body: dict | None = None, **headers: str) -> dict:
    headers |= {"Authorization": f"Bearer {os.environ['SILKLINE_API_KEY']}", "Content-Type": "application/json", "User-Agent": "silkline-example"}
    data = json.dumps(body).encode() if body is not None else None
    try:
        with urllib.request.urlopen(urllib.request.Request(API + path, data=data, method=method, headers=headers), timeout=120) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        error = json.load(e).get("error", {})
        sys.exit(f"{e.code} {error.get('code')}: {error.get('message')}")


def threaded(records: list[dict]) -> list[dict]:
    """Each top-level comment in the order received, followed by its replies, oldest first."""
    replies: dict[str, list[dict]] = {}
    for r in records:
        if r.get("parentCommentId"):
            replies.setdefault(r["parentCommentId"], []).append(r)
    rows = []
    for r in records:
        if not r.get("parentCommentId"):
            rows += [r, *sorted(replies.pop(r["commentId"], []), key=lambda x: x["createdAt"])]
    return rows + [r for orphans in replies.values() for r in orphans]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("video", help="a Douyin video link, a v.douyin.com share link or the numeric video ID")
    ap.add_argument("--limit", type=int, default=1000, help="most records to fetch and pay for, replies included (up to 10,000)")
    ap.add_argument("--replies", type=int, default=20, help="most replies to fetch for one comment (comments with a single reply are not expanded)")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    body = {"videos": [a.video], "includeReplies": True, "maxRepliesPerComment": a.replies, "limit": a.limit}
    key = "comments-" + hashlib.sha256((time.strftime("%Y-%m-%d", time.gmtime()) + json.dumps(body, sort_keys=True)).encode()).hexdigest()[:32]
    job = call("POST", "/v1/douyin/comments/jobs", body, **{"Idempotency-Key": key})["data"]
    while job["status"] in ("queued", "running", "cancelling"):
        time.sleep(5)
        job = call("GET", f"/v1/jobs/{job['id']}")["data"]

    records, offset = [], 0
    while job["items"] and offset is not None:
        page = call("GET", f"/v1/jobs/{job['id']}/results?offset={offset}&limit=1000")
        records += page["data"]
        offset = page["next_offset"]
    with open(a.out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS, extrasaction="ignore")
        w.writeheader()
        w.writerows(threaded(records))
    replies = sum(bool(r.get("parentCommentId")) for r in records)
    print(f"{len(records) - replies} comments and {replies} replies to {a.out}; job {job['status']} ({job.get('reason') or 'complete'}); charged {job.get('charged_usd', '0')} USD")
    return 0 if job["status"] in ("succeeded", "partial") else 1


if __name__ == "__main__":
    sys.exit(main())
