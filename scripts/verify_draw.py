"""Rebuild the cross-market screen and sample from the archived URL hashes."""
import gzip, csv,hashlib
from pathlib import Path
from collections import defaultdict
base=Path(__file__).resolve().parents[1]/'data'
coverage=defaultdict(set)
with gzip.open(base/'frame.csv.gz','rt') as f:
 frame=list(csv.DictReader(f))
for r in frame:coverage[r['term']].add((r['host'],r['market']))
eligible={t for t,items in coverage.items() if len(items)>=4 and len(set(m for h,m in items))==3}
pools=defaultdict(list)
for r in frame:
 if r['term'] in eligible:pools[r['host']].append((r['draw_key'],r['url_sha256']))
expected={h:sorted(items)[:100] for h,items in pools.items()}
actual=defaultdict(list)
for r in csv.DictReader(open(base/'observations.csv')):
 assert hashlib.sha256(r['url'].encode()).hexdigest()==r['id']
 actual[r['host']].append((hashlib.sha256(('gulf-common-v2|'+r['url']).encode()).hexdigest(),r['id']))
assert expected==actual
print(len(actual),'storefronts,',sum(map(len,actual.values())),'URLs,',len(eligible),'shared labels')
