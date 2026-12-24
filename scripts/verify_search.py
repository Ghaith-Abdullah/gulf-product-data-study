"""Recalculate search visibility from the frozen public records, offline."""
import csv
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlsplit

DATA = Path(__file__).resolve().parents[1] / "data"


def rows(name):
    with (DATA / name).open(encoding="utf-8-sig", newline="") as source:
        return list(csv.DictReader(source))


def key(row):
    return row["market"], row["host"].lower().removeprefix("www.")


stores = {key(row): row for row in rows("storefronts.csv")}
original = rows("discovery-hosts.csv")
assert len(stores) == 60
assert len({(r["market"], r["category"]) for r in original}) == 12
queries = defaultdict(list)
matched = defaultdict(list)
positions = defaultdict(list)
for row in rows("search-results.csv"):
    query = row["market"], row["query"]
    pos = int(row["position"])
    queries[query].append(pos)
    host = urlsplit(row["url"]).hostname.removeprefix("www.")
    assert host == row["host"]
    assert int(row["panel_market_match"]) == int(key(row) in stores)
    if key(row) in stores:
        matched[query].append(pos)
        positions[key(row)].append(pos)

assert len(queries) == 12
assert all(sorted(v) == list(range(1, 11)) for v in queries.values())
assert len(matched) == 11 and sum(map(len, matched.values())) == 44
assert set(positions) == set(stores).intersection(map(key, original))
counts = [sum(min(v) <= n for v in positions.values()) for n in (1, 3, 5, 10)]
assert counts == [7, 10, 15, 25]
print("Cumulative stores at positions 1, 3, 5, 10", counts)

for market in ("AE", "QA", "SA", "All"):
    group = [stores[k] for k in positions if market in (k[0], "All")]
    base = [int(r["description_base"]) for r in group]
    flags = [int(r["blank_or_name"]) for r in group]
    totals = len(group), sum(bool(x) for x in base), sum(bool(x) for x in flags), sum(flags), sum(base)
    print("| {} | {} | {} | {} | {} / {:,} |".format(market, *totals))
    if market == "All":
        assert totals == (25, 22, 11, 200, 1715)
