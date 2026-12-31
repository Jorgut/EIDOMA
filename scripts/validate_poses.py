#!/usr/bin/env python3
"""Validate muse-persona pose taxonomy + seed data (stdlib only)."""
import json, pathlib, sys
base = pathlib.Path(__file__).resolve().parent.parent / "data" / "poses"
tax = json.loads((base / "taxonomy.json").read_text())
seed = json.loads((base / "poses.seed.json").read_text())
cats = {(c["scope"], c["id"]) for c in tax["categories"]}
total = sum(c["target_groups"] for c in tax["categories"])
assert total == tax["total_groups"] == 153, total
ids = [p["id"] for p in seed["poses"]]
assert len(ids) == len(set(ids)) == seed["count"]
for p in seed["poses"]:
    assert (p["scope"], p["category"]) in cats, p["id"]
    assert set(p["views"]) == set(tax["views"]), p["id"]
    if p["rating"] == "adult":
        assert p["safe_mode_visible"] is False, p["id"]
print(f"OK taxonomy=153 seed={seed['count']} categories={len(cats)}")
