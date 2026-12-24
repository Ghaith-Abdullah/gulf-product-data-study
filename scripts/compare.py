from pathlib import Path
import gzip,json,csv,re,html
from lxml import html as lh
def normalize(s):return ' '.join(html.unescape(s).casefold().split())
def matches(key,desc):
 d=lh.fromstring(gzip.decompress((Path('html')/key).read_bytes()).decode(errors='replace'),parser=lh.HTMLParser(no_network=True))
 for el in d.xpath('//script|//noscript|//style|//template|//svg'):el.drop_tree()
 val=normalize(' '.join(d.itertext()))
 prefix=normalize(desc.rstrip('… .'))
 if len(prefix)<45:return ''
 i=val.find(prefix)
 if i<0:return ''
 tail=val[i+len(prefix):].lstrip()
 if not tail or tail.startswith(('…','...')):return ''
 return prefix[-32:]+' | '+tail[:75]
if __name__=='__main__':
 out={}
 for f in Path('audit').iterdir():
  try:a=json.loads(f.read_text())
  except:continue
  if len(set(a.get('descs',[])))==1 and a['descs'][0].endswith(('…','...')):
   c=matches(f.name,a['descs'][0])
   if c:out[f.name]=c
 Path('continuations.json').write_text(json.dumps(out,ensure_ascii=False))
 print(len(out),list(out.values())[:5])
