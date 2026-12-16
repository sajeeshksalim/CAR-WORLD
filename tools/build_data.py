"""Builds data/cars.json for CAR WORLD.

Run:  python3 tools/build_data.py
Bump VERSION every time prices/specs change, so installed apps pick up the update.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))

import common
import data_japan_korea, data_usa, data_europe, data_china_india, data_discontinued  # noqa: F401  (registers data)
from faults import faults_for, WARNING_LIGHTS

VERSION = 2
UPDATED = "2026-12-16"

ids = [c["id"] for c in common.CARS]
dupes = {i for i in ids if ids.count(i) > 1}
assert not dupes, dupes
brand_ids = {b["id"] for b in common.BRANDS}
missing = {c["brand"] for c in common.CARS} - brand_ids
assert not missing, missing

for c in common.CARS:
    c["faults"] = faults_for(c)
    assert len(c["faults"]) >= 3, c["id"]

out = {"version": VERSION, "updated": UPDATED, "currency": "SAR", "brands": common.BRANDS, "cars": common.CARS,
       "warningLights": WARNING_LIGHTS}
path = os.path.join(os.path.dirname(__file__), "..", "data", "cars.json")
with open(path, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print(f"{len(common.BRANDS)} brands, {len(common.CARS)} cars -> data/cars.json")
