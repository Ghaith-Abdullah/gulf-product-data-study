from pathlib import Path
import re,csv,json,hashlib,collections,gzip
from collections import Counter,defaultdict
dest=Path('data')
def write(name,rows):
 with open(dest/name,'w') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def sha(x):return hashlib.sha256(x.encode()).hexdigest()
states={};history=defaultdict(list)
for filename in ['results.log','redirects.log']:
 for line in open(filename):
  h,k,s,t,*urls=line.split()
  states[k]=(s,t,urls);history[k].append(s)
continuations=json.load(open("continuations.json"))
rows=[];extr={};seen=set();dup=Counter()
for r in csv.DictReader(open('selection.csv')):
 k=sha(r['url']);s,t,u=states.get(k,('pending','',[]))
 file=Path('audit')/k
 a=json.loads(file.read_text()) if file.exists() else {}
 cid=(r['host'],a.get('canonical') or (u or [r['url']])[0])
 status='unassessed'
 count=a.get('jsonld',0)+a.get('microdata',0)
 if a and s=='200':
  status='none' if not count else 'multiple' if count>1 else 'single'
  if status=='single':
   if cid in seen:status='repeat'
   seen.add(cid)
 r.update(id=k,fetch_history='>'.join(history[k]),final_status=s,utc=t,final_url=(u or [r['url']])[0],html_sha256=a.get('source_sha256',''),canonical=a.get('canonical','') if a.get('canonical','').startswith('https://') else '',jsonld=a.get('jsonld',''),microdata=a.get('microdata',''),assessment=status)
 n=a.get('names',[]);d=a.get('descs',[])
 ok=status=='single'
 name=n[0] if n else '';desc=d[0] if d else ''
 descok=ok and len(set(d))==1 and bool(desc)
 r.update(name_length=len(name) if ok else '',description_length=len(desc) if descok else '',description_hash=sha(desc.casefold()) if descok else '',missing_description=int(not d) if ok else '',multiple_descriptions=int(len(set(d))>1) if ok else '',no_spec_field=int(not a['specs']) if ok else '',no_identifier=int(not a['identifier']) if ok else '',long_name=int(len(name)>150) if ok and name else '',long_description=int(len(desc)>5000) if descok else '',short_description=int(len(desc)<30) if descok else '',ellipsis=int(desc.endswith(('…','...'))) if descok else '',name_as_description=int(name.casefold()==desc.casefold()) if descok and name else '',currency='|'.join(a.get('currencies',[])))
 if descok:dup[(r['host'],r['description_hash'])]+=1
 r['longer_in_html']=int(k in continuations) if descok else ''
 r['empty_or_repeated_name']=int(not d or (descok and name.casefold()==desc.casefold())) if ok and len(set(d))<=1 else ''
 dims=re.search(r'\b\d+(?:[.,]\d+)?\s*(?:cm|mm)?\s*[x×]\s*\d+(?:[.,]\d+)?\s*(?:cm|mm)?\s*[x×]\s*\d+(?:[.,]\d+)?\s*(?:cm|mm)\b',name,re.I)
 r['triple_without_dimensions']=int(not set(a['props']).intersection(('width','height','depth'))) if ok and dims else ''
 r['other_currency']=int({'AE':'AED','QA':'QAR','SA':'SAR'}[r['market']] not in a['currencies']) if ok and a['currencies'] else ''
 rows.append(r)
for r in rows:r['reused_description']=int(dup[(r['host'],r['description_hash'])]>1) if r['description_hash'] else ''
write('observations.csv',rows)
print(Counter(x['assessment'] for x in rows),Counter(x['final_status'] for x in rows))
