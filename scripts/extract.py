"""Read initial HTTP responses saved as gzipped HTML under their URL digest."""
import json, re, gzip, hashlib, html, unicodedata
from lxml import html as lh
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
def norm(x):
 return ' '.join(unicodedata.normalize('NFC',html.unescape(re.sub(r'<[^>]+>', ' ',x))).split()) if isinstance(x,str) else ''
def items(x):return x if isinstance(x,list) else [x]
def find(o):
 if isinstance(o,list):
  for v in o:yield from find(v)
 if isinstance(o,dict):
  if any(str(t).rstrip('/').split('/')[-1].lower()=='product' for t in items(o.get('@type'))):yield o
  for v in o.values():yield from find(v)
def values(o,k):
 return [norm(str(v)) for v in items(o.get(k)) if isinstance(v,(str,int,float)) and norm(str(v))]
def one(o,k):
 v=values(o,k);return v[0] if v else ''
def page(b):
 d=lh.fromstring(b.decode('utf-8','replace'),parser=lh.HTMLParser(no_network=True))
 title=norm(d.xpath('string(//title)'))
 canonical=d.xpath('//link[@rel="canonical"]/@href')
 ld=[];bad=0;micro=[]
 for tag in d.xpath('//script[@type]'):
  if tag.get('type','').lower().split(';')[0].strip()!='application/ld+json':continue
  try:ld.extend(find(json.loads((tag.text or '').strip().strip('\ufeff'))))
  except (ValueError,RecursionError):bad+=1
 for node in d.xpath('//*[@itemscope and @itemtype]'):
  if not any(t.rstrip('/').endswith('/Product') for t in node.get('itemtype').split()):continue
  obj={}
  for prop in node.xpath('.//*[@itemprop]'):
   if next((a for a in prop.iterancestors() if 'itemscope' in a.attrib),None) is not node:continue
   for k in prop.get('itemprop').split():
    obj.setdefault(k,[]).append(prop.get('content') or prop.get('href') or prop.get('src') or prop.text_content())
  micro.append(obj)
 result=dict(title=title,canonical=canonical[0] if canonical else '',jsonld=len(ld),microdata=len(micro),invalid_blocks=bad)
 if len(ld)+len(micro)!=1:return result
 o=(ld+micro)[0]
 names=values(o,'name');descs=values(o,'description')
 offers=[a for a in items(o.get('offers')) if isinstance(a,dict)]
 result.update(names=names,descs=descs,sku=one(o,'sku'),currencies=sorted(set(one(a,'priceCurrency') for a in offers if one(a,'priceCurrency'))),
  specs=any(bool(o.get(k)) for k in ['additionalProperty','width','height','depth','weight','size','material','color','model','pattern']),
  props=sorted(o.keys()),identifier=any(values(o,k) for k in ['sku','mpn','gtin','gtin8','gtin12','gtin13','gtin14']),image=bool(o.get('image')))
 return result
def run(file):
 try:
  b=gzip.decompress(file.read_bytes())
  r=page(b);r['source_sha256']=hashlib.sha256(b).hexdigest()
  (Path('audit')/file.name).write_text(json.dumps(r,ensure_ascii=False))
 except Exception as e:print(file.name,str(e)[:40])
if __name__=='__main__':
 Path('audit').mkdir(exist_ok=True)
 todo=[f for f in Path('html').iterdir() if not (Path('audit')/f.name).exists()]
 with ProcessPoolExecutor(max_workers=3) as pool:list(pool.map(run,todo,chunksize=10))
