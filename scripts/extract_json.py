#!/usr/bin/env python3
"""Pull the ledger JSON out of `droid exec -o json` output and validate its shape.

Usage: extract_json.py <droid-output.json> <ledger.json>
"""
import json
import sys

raw = json.load(open(sys.argv[1]))
if raw.get("is_error"):
    sys.exit(f"Droid run failed: {raw.get('result')}")

text = raw["result"]
start, end = text.find("{"), text.rfind("}")
if start < 0 or end < start:
    sys.exit(f"No JSON object in Droid's answer:\n{text}")
ledger = json.loads(text[start:end + 1])

for key in ("summary", "nice", "naughty"):
    if key not in ledger:
        sys.exit(f"Ledger is missing '{key}'")
for entry in ledger["nice"] + ledger["naughty"]:
    for key in ("kind", "ref", "reason"):
        if key not in entry:
            sys.exit(f"Ledger entry missing '{key}': {entry}")

json.dump(ledger, open(sys.argv[2], "w"), indent=2)
print(f"Ledger OK: {len(ledger['nice'])} nice, {len(ledger['naughty'])} naughty")
