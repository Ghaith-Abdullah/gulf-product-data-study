from collections import Counter,defaultdict
from pathlib import Path
import hashlib, re,csv
from urllib.parse import unquote
terms={
'Electronics':'charger cable headphones headphone headset earphones earphone earbuds earbud speaker mouse keyboard monitor laptop smartphone smartwatch powerbank tablet soundbar television tv camera projector router airpods ipad iphone galaxy earbuds watch adapter air-conditioner refrigerator freezer washing-machine vacuum-cleaner microwave oven dishwasher kettle blender mixer toaster fryer grinder juicer coffee-machine coffee-maker hair-dryer iron-box',
'Furniture':'sofa couch armchair chair stool bench ottoman nightstand night-stand coffee-table side-table dining-table end-table console-table table desk bed wardrobe dresser bookcase cabinet shelf shelves sideboard chest recliner sectional',
'Home':'pillowcase pillowcases pillow pillows cushion cushions mattress comforter blanket quilt duvet bedsheet bedspread bed-sheet sheet towel towels bathrobe curtain curtains rug carpet mirror lamp vase candle lantern clock frame chandelier pendant-light planter basket mat',
'Household':'pan frying-pan saucepan skillet pot cookware casserole wok grill knife knives fork spoon plate plates bowl bowls dinnerware mug cup tumbler flask bottle glasses wine-glass glass-set jug kettle dish tray cutlery spatula ladle whisk turner container lunch-box jar rack organizer dispenser mop broom brush bin drill screwdriver hammer pliers wrench scissors tongs'
}
vocab={w:g for g,v in terms.items() for w in v.split()}
pat=re.compile('(?:^|-)('+'|'.join(sorted(vocab,key=len,reverse=True))+')(?=-|$)')
def classify(s):
 s=re.sub('[^a-z0-9]+','-',unquote(s).lower())
 if re.search(r'-(?:cover-for|case-for|case|cases|protector|strap|band|refill|replacement|sleeve|mount|holder|protector|bag|backpack|guard|spare|toy|doll|shoes|shirt|dress|perfume)(?:-|$)',s):return
 m=pat.search(s)
 if m:return m[1]
def digest(s):return hashlib.sha256(('gulf-common-v2|'+s).encode()).hexdigest()
def rows():
 for l in open('data/stores.txt'):
  market,*hosts=l.split()
  for h in hosts:
   for url in Path('shelf',h).read_text().splitlines():
    path=url.split(h,1)[1].strip('/')
    if re.search('(/|^)(blogs|blog|collections|category|categories|brands|pages|product-category|product-tag|news|fr|ar|bh|kw|oman_en|privilege-club|offer|en-ae-invalid)/',path):continue
    req={'www.homeboxstores.com':'sa/en/buy-','www.tavolashop.com':'sa-en/','www.homecentre.com':'ae/en/buy-','www.alsaadhome.com':'en/sar/','www.panhomestores.com':'qatar_en/','www.zarahome.com':'ae/en/','www.saco.sa':'en/product/','gcc.luluhypermarket.com':'en-qa/','www.kitchensouq.com':'uae_en/','www.hardwarecity.sa':'en/products/','www.carrefourksa.com':'mafsau/en/','alhome.com':'en/products/','homehouse-sa.com':'en/products/','www.aljameel.com.qa':'en/products/','www.althahanifurnitureshop.com':'products/','horoofmarket.com':'en/products/','startech.qa':'product/'}
    if not path.startswith(req.get(h,'')):continue
    name=max(path.split('/'),key=len)
    if len(name)<10 or name.endswith('.xml'):continue
    v=classify(name)
    if v:yield market,h,v,url
if __name__=='__main__':
 found=defaultdict(set);data=list(rows());csv.writer(open('pool.csv','w')).writerows(data)
 for m,h,v,u in data:found[v].add((m,h))
 common={v for v in found if len(set(m for m,h in found[v]))>=3 and len(found[v])>=4}
 stores=defaultdict(list)
 for m,h,v,u in data:
  if v in common:stores[m,h].append((digest(u),v,u))
 with open('selection.csv','w') as f:
  w=csv.writer(f);w.writerow(['market','host','family','term','url','draw'])
  for (m,h),a in sorted(stores.items(),key=lambda x:(x[0][0],-len(x[1]))):
   print(m,h,len(a),Counter(v for _,v,u in a).most_common(1)[0])
   for i,(_,v,u) in enumerate(sorted(a)[:100]):w.writerow([m,h,vocab[v],v,u,i+1])
 print(len(common),len(data))
