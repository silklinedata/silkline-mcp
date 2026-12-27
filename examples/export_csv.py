"""Export one Silkline Data endpoint to a CSV file, page by page, without passing a spending cap.

    export SILKLINE_API_KEY=slk_...
    python3 examples/export_csv.py xiaohongshu/search '{"keyword": "防晒霜"}' --records 200 --max-usd 0.50 --out sunscreen.csv

It pages with the cursor each answer returns, stops at --records, when the listing ends, or before the next
call could pass --max-usd (worked out from the public catalog's prices), removes duplicate records by their id, and writes a CSV
that Excel opens with Chinese text intact. Standard library only.
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import sys
import urllib.error
import urllib.request

API = os.environ.get("SILKLINE_API_BASE", "https://api.silklinedata.com")
SITE = os.environ.get("SILKLINE_SITE", "https://silklinedata.com")
ID_FIELDS = ("noteId", "awemeId", "postId", "commentId", "itemId", "id", "url")


def request(method: str, path: str, body: dict | None = None) -> dict:
    headers = {"Authorization": f"Bearer {os.environ['SILKLINE_API_KEY']}", "Content-Type": "application/json", "User-Agent": "silkline-example"}
    data = json.dumps(body).encode() if body is not None else None
    try:
        with urllib.request.urlopen(urllib.request.Request(API + path, data=data, method=method, headers=headers), timeout=120) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        error = json.load(e).get("error", {})
        sys.exit(f"{e.code} {error.get('code')}: {error.get('message')}")


def page_cost(endpoint: str) -> float:
    """The most one call of up to 100 records can cost on this endpoint: every record at the highest price, or the
    minimum for each source page it spans, whichever is more (the public catalog's figures)."""
    with urllib.request.urlopen(urllib.request.Request(SITE + "/api/public-catalog", headers={"User-Agent": "silkline-example"}), timeout=60) as r:
        catalog = json.load(r)["data"]
    tool, mode = endpoint.split("/")
    for t in catalog["tools"]:
        for m in t["modes"] if t["tool"] == tool else []:
            if m["mode"] == mode:
                per_record = max(float(e["price_usd"]) for e in m["events"])
                pages = -(-100 // m["page_size"]) if m.get("pages") and m.get("page_size") else 1
                return max(100 * per_record, pages * float(m["min_request_usd"]))
    sys.exit(f"no endpoint {endpoint}: see search_endpoints or {SITE}/platforms")


def cell(value: object) -> object:
    return json.dumps(value, ensure_ascii=False) if isinstance(value, (dict, list)) else value


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("endpoint", help='for example "xiaohongshu/search"')
    ap.add_argument("params", help="the endpoint's parameters as JSON")
    ap.add_argument("--records", type=int, default=100)
    ap.add_argument("--max-usd", type=float, required=True, help="stop before the total could pass this")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    worst_page = page_cost(a.endpoint)
    rows: list[dict] = []
    seen: set[str] = set()
    spent, cursor, duplicates, why = 0.0, None, 0, "records reached"
    while len(rows) < a.records:
        if spent + worst_page > a.max_usd:
            why = f"the next page could pass --max-usd {a.max_usd}"
            break
        body = {**json.loads(a.params), "limit": min(100, a.records - len(rows))}
        if cursor:
            body["cursor"] = cursor
        answer = request("POST", f"/v1/{a.endpoint}", body)
        spent += float(answer["meta"]["charged_usd"])
        for record in answer["data"]:
            key = next((str(record[f]) for f in ID_FIELDS if record.get(f)), json.dumps(record, sort_keys=True))
            if key in seen:
                duplicates += 1
                continue
            seen.add(key)
            rows.append(record)
        cursor = answer.get("cursor")
        if not cursor or not answer["data"]:
            why = "the listing ended"
            break

    columns = list(dict.fromkeys(k for r in rows for k in r))
    with open(a.out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=columns)
        w.writeheader()
        w.writerows({k: cell(v) for k, v in r.items()} for r in rows)
    print(f"{len(rows)} records to {a.out} ({duplicates} duplicates removed); stopped: {why}; charged {spent:.4f} USD")
    return 0


if __name__ == "__main__":
    sys.exit(main())
