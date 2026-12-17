"""Publish authorized JSON feeds; no scraping or invented rankings."""
import json, os, pathlib, datetime, urllib.request, statistics
root=pathlib.Path(__file__).parent; data=root/'data'; data.mkdir(exist_ok=True)
now=datetime.datetime.now(datetime.timezone.utc); year=now.year+(now.month>=8)
for y in range(year,year+3):
 p=data/f'rookies-{y}.json'
 if not p.exists(): p.write_text(json.dumps({'year':y,'status':'Awaiting verified prospect data','prospects':[]},indent=2)+'\n')
urls=json.loads(os.getenv('ROOKIE_FEEDS','[]'))
if not urls: print('No authorized feeds configured; existing boards retained.'); raise SystemExit(0)
feeds=[]
for url in urls:
 if not url.startswith('https://'): raise ValueError('HTTPS required')
 with urllib.request.urlopen(url,timeout=30) as f: feeds.append(json.load(f))
for y in sorted({int(f['year']) for f in feeds}):
 rows={}; names=set()
 for f in [f for f in feeds if int(f['year'])==y]:
  source=f['source']; assert source not in names; names.add(source); seen=set()
  for r in f['prospects']:
   key=r['id']; assert key not in seen and r['pos'] in ['QB','RB','WR','TE']; seen.add(key)
   x=rows.setdefault(key,{'id':key,'name':r['name'],'pos':r['pos'],'sources':{}})
   assert x['name']==r['name'] and x['pos']==r['pos']
   if r.get('rank') is not None:
    rank=r['rank']; assert isinstance(rank,int) and rank>0; x['sources'][source]=rank
   for k in ['school','college','combine','nfl_team','nfl_pick','sleeper_id','scouting']:
    if r.get(k) is not None: x[k]=r[k]
 if not rows: raise ValueError('Empty feed; retain prior board')
 p=data/f'rookies-{y}.json'; old=json.loads(p.read_text()) if p.exists() else {}; prior={r['id']:r.get('rank') for r in old.get('prospects',[])}
 if len(rows)<len(prior)*.7: raise ValueError('Coverage fell sharply; review feed')
 ranked=sorted(rows.values(),key=lambda r:statistics.mean(r['sources'].values()) if r['sources'] else float('inf')); i=0
 for r in ranked:
  r['source_count']=len(r['sources']); r['rank']=None
  if r['source_count']: i+=1; r['rank']=i
  r['previous_rank']=prior.get(r['id'])
 out={'year':y,'status':'Mean available source ranks; coverage varies','updated':now.isoformat(),'prospects':ranked}
 if old.get('prospects')==ranked: continue
 if p.exists():
  snap=data/'snapshots'; snap.mkdir(exist_ok=True); (snap/f'{y}-{now:%Y%m%dT%H%M%S}.json').write_text(p.read_text())
 p.write_text(json.dumps(out,indent=2)+'\n')
