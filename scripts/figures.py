"""Render the study figures from the published tables."""
import csv
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
root=Path(__file__).resolve().parents[1]
def read(n):return list(csv.DictReader(open(root/'data'/f'{n}.csv')))
rates={(x['market'],x['screen']):x for x in read('rates')}
cov={x['market']:x for x in read('coverage')}
names={'AE':'UAE','QA':'Qatar','SA':'Saudi Arabia','All':'All markets'}
navy='#05292e';dark='#002024';mint='#92f5d6';teal='#027864';muted='#465d62';pale='#eef5f2'
def start(n,title,sub,foot):
 global fig,ax
 fig=plt.figure(figsize=(14,9),dpi=145,facecolor='white')
 ax=fig.add_axes([0,0,1,1]);ax.axis('off');ax.set(xlim=(0,1),ylim=(0,1))
 box(0,.785,1,.215,navy)
 tx(.045,.947,'D Y N A M I C   O R D      /      G U L F   R E T A I L    +    P R O D U C T   D A T A',11,mint,True)
 tx(.948,.947,n+'    /    03',12,mint,True,'right')
 tx(.045,.878,title,26,'white',True);tx(.045,.819,sub,13,'#d1e7e5')
 tx(.045,.092,foot,11,muted)
 tx(.045,.038,'Ghaith Abdullah    /    Dynamic ORD     •     December 2026',11,teal,True)
 tx(.952,.038,'GULF RETAIL PRODUCT DATA STUDY',10,muted,True,'right')
def box(x,y,w,h,c):ax.add_patch(Rectangle((x,y),w,h,fc=c,ec='none'))
def tx(x,y,t,s,c=navy,b=False,a='left'):ax.text(x,y,t,size=s,color=c,fontweight='bold' if b else 'normal',ha=a,va='center')
def save(n):fig.savefig(root/'figures'/f'{n}.png');plt.close(fig)
start('01','From a sitemap URL to one product record','Each row follows one market through the same checks. Counts refer to sampled URLs.','One record excludes repeated canonical URLs. A page can contain several records for valid product variants.')
for j,(title,x) in enumerate(zip(['Market','Drawn','Parsed','No Product','Multiple','Repeat','One record'],[.045,.28,.408,.548,.67,.783,.93])):tx(x,.717,title,13,teal,True,'left' if not j else 'right')
for i,(m,name) in enumerate(names.items()):
 y=.624-i*.126
 box(.03,y-.051,.94,.102,[pale,'white',pale,navy][i])
 for j,(t,x) in enumerate(zip([name]+[f"{int(cov[m][k]):,}" for k in ['drawn','parsed','none','multiple','repeat','single']],[.045,.28,.408,.548,.67,.783,.93])):
  tx(x,y,t,16,'white' if i==3 else navy,j in (0,6),'left' if not j else 'right')
save('coverage')
start('02','What did the description add?','Share of records with a blank description or a description identical to the product name.','Base includes records with zero or one distinct description. Each bar shows affected records divided by eligible records.')
for i,(m,name) in enumerate(names.items()):
 y=.65-.132*i
 r=rates[m,'empty_or_repeated_name'];v=float(r['percent'])
 tx(.045,y,name,15,navy,True);box(.24,y-.025,.47,.05,pale);box(.24,y-.025,.47*v/50,.05,teal if i!=3 else navy)
 tx(.805,y,f'{v:.1f}%',16,teal,True,'right');tx(.95,y,f"{int(r['flagged']):,} / {int(r['assessed']):,}",13,navy,False,'right')
for x in range(0,51,10):tx(.24+.47*x/50,.17,f'{x}%',10,muted,False,'center')
save('descriptions')
start('03','Product data signals by market','Each cell shows a percentage and the underlying count. A single page can appear in several rows.','¹ Among names with three measurements.    ² Currency differs from market convention. Review before drawing conclusions.')
for m,x in zip(names,[.428,.58,.732,.884]):tx(x,.744,names[m],12,teal,True,'center')
for i,(k,name) in enumerate([('missing_description','Blank description'),('name_as_description','Description repeats name'),('reused_description','Reused description'),('longer_in_html','Text continues on page'),('short_description','Description under 30'),('long_description','Description over 5,000'),('long_name','Name over 150'),('multiple_descriptions','Several descriptions'),('triple_without_dimensions','No direct size fields¹'),('other_currency','Different currency²'),('no_identifier','No SKU, MPN or GTIN'),('no_spec_field','No tracked specification')]):
 y=.694-i*.049
 tx(.045,y,name,12,navy,True)
 for m,x in zip(names,[.428,.58,.732,.884]):
  r=rates[m,k];v=float(r['percent']);box(x-.074,y-.0227,.148,.0454,navy if v>=50 else '#bde9da' if v>=10 else pale)
  tx(x,y+.009,f'{v:.1f}%',11,'white' if v>=50 else navy,True,'center');tx(x,y-.012,f"{r['flagged']} / {r['assessed']}",8.5,mint if v>=50 else muted,False,'center')
save('signals')
