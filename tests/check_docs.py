"""Checks this repository against the live API: every endpoint named in the docs exists, every price table row matches
https://silklinedata.com/pricing.json, and every manifest is valid JSON. Run: python3 tests/check_docs.py"""
import json
import re
import sys
import urllib.request
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAMED = re.compile(r'"endpoint": "([a-z0-9-]+/\w+)"|/v1/([a-z0-9-]+/\w+)')
NOT_ENDPOINTS = {"demo", "jobs"}


def problems(prices: dict) -> list[str]:
    found = []
    for path in sorted(ROOT.rglob("*.json")):
        try:
            json.loads(path.read_text())
        except ValueError as e:
            found.append(f"{path.relative_to(ROOT)}: {e}")
    for path in sorted(ROOT.rglob("*.md")):
        for number, line in enumerate(path.read_text().splitlines(), 1):
            for name in {a or b for a, b in NAMED.findall(line)}:
                where = f"{path.relative_to(ROOT)}:{number} {name}"
                if name.split("/")[0] in NOT_ENDPOINTS:
                    continue
                if name not in prices:
                    found.append(f"{where}: no such endpoint")
                elif line.startswith("|") and re.search(r"\$|美元", line):
                    shown = {Decimal(n) for n in re.findall(r"\d+(?:\.\d+)?", line.split(name, 1)[1])}
                    each = [Decimal(p) for p in prices[name]["per_record_usd"].values()]
                    least = Decimal(prices[name]["minimum_per_page_usd"])
                    if least not in shown or not any(p in shown or p * 1000 in shown for p in each):
                        found.append(f"{where}: live price is {each} per record, {least} minimum per page")
    return found


if __name__ == "__main__":
    request = urllib.request.Request("https://silklinedata.com/pricing.json", headers={"User-Agent": "silkline-mcp-docs-check"})
    with urllib.request.urlopen(request, timeout=30) as answer:
        listed = {e["path"].removeprefix("/v1/").removesuffix("/jobs"): e for e in json.load(answer)["endpoints"]}
    bad = problems(listed)
    print("\n".join(bad) or f"docs match the {len(listed)} live endpoints")
    sys.exit(bool(bad))
