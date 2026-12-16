"""Builds data/cars.json for CAR WORLD.

Run:  python3 tools/build_data.py
Bump VERSION every time prices/specs change, so installed apps pick up the update.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))

import common
import data_japan_korea, data_usa, data_europe, data_china_india, data_discontinued, data_more  # noqa: F401  (registers data)
from faults import faults_for, WARNING_LIGHTS
from trims import TRIMS

VERSION = 3
UPDATED = "2026-12-16"

ids = [c["id"] for c in common.CARS]
dupes = {i for i in ids if ids.count(i) > 1}
assert not dupes, dupes
brand_ids = {b["id"] for b in common.BRANDS}
missing = {c["brand"] for c in common.CARS} - brand_ids
assert not missing, missing

by_id = {c["id"]: c for c in common.CARS}
bad = [k for k in TRIMS if k not in by_id]
assert not bad, ("trims for unknown car ids", bad)
for k, lst in TRIMS.items():
    by_id[k]["trims"] = [{"name": n, "price": int(p * 1000) if p else 0, "note": note} for n, p, note in lst]

for c in common.CARS:
    c["faults"] = faults_for(c)
    assert len(c["faults"]) >= 3, c["id"]

out = {"version": VERSION, "updated": UPDATED, "currency": "SAR", "brands": common.BRANDS, "cars": common.CARS,
       "warningLights": WARNING_LIGHTS}
path = os.path.join(os.path.dirname(__file__), "..", "data", "cars.json")
with open(path, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print(f"{len(common.BRANDS)} brands, {len(common.CARS)} cars -> data/cars.json")
