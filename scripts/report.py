"""Recalculate every market rate from the published row-level evidence."""
import csv
from pathlib import Path
from collections import Counter
base=Path(__file__).resolve().parents[1]/'data'
rows=list(csv.DictReader(open(base/'observations.csv')))
assert len(set(r['url'] for r in rows))==len(rows)
markets=['AE','QA','SA','All']
metrics=['missing_description','no_spec_field','no_identifier','long_name','long_description','short_description','ellipsis','name_as_description','reused_description','multiple_descriptions','longer_in_html','empty_or_repeated_name','triple_without_dimensions','other_currency']
with open(base/'rates.csv','w') as f,open(base/'coverage.csv','w') as g:
 writer=csv.writer(f);writer.writerow(['market','screen','flagged','assessed','percent','stores_flagged','stores_assessed'])
 cov=csv.writer(g);cov.writerow(['market','stores','drawn','parsed','none','multiple','repeat','single'])
 for m in markets:
  group=[r for r in rows if m=='All' or r['market']==m]
  cnt=Counter(r['assessment'] for r in group)
  cov.writerow([m,len(set(r['host'] for r in group)),len(group),len(group)-cnt['unassessed']]+[cnt[v] for v in ['none','multiple','repeat','single']])
  for key in metrics:
   valid=[r for r in group if r[key]!='']
   flags=[r for r in valid if r[key]=='1']
   writer.writerow([m,key,len(flags),len(valid),round(len(flags)*100/len(valid),2) if valid else '',len(set(r['host'] for r in flags)),len(set(r['host'] for r in valid))])
with open(base/'storefronts.csv','w') as f:
 w=csv.writer(f)
 w.writerow(['market','host','sampled','single','description_base','blank_or_name','percent'])
 for h in sorted(set(r['host'] for r in rows)):
  group=[r for r in rows if r['host']==h]
  test=[r for r in group if r['empty_or_repeated_name']!='']
  n=sum(r['empty_or_repeated_name']=='1' for r in test)
  w.writerow([group[0]['market'],h,len(group),sum(r['assessment']=='single' for r in group),len(test),n,round(n*100/len(test),2) if test else ''])
