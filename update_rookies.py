"""Refresh DynastyProcess single-QB values and observed draft classes. Fail closed."""
import csv, datetime as dt, io, json, pathlib, re, urllib.request, math
ROOT=pathlib.Path(__file__).parent/'data'; ROOT.mkdir(exist_ok=True)
BASE='https://raw.githubusercontent.com/dynastyprocess/data/master/files/'
NOW=dt.datetime.now(dt.timezone.utc); STAMP=NOW.isoformat()
def fetch(name):
    with urllib.request.urlopen(BASE+name,timeout=45) as f:
        return list(csv.DictReader(io.StringIO(f.read().decode('utf-8-sig'))))
def read(p): return json.loads(p.read_text()) if p.exists() else {}
def num(x):
    try:
        n=float(x); return n if math.isfinite(n) and n>=0 else None
    except (TypeError,ValueError): return None
def ident(x): return str(x or '').strip().removesuffix('.0')
def publish(p,obj,compare):
    old=read(p)
    if compare(old)==compare(obj): return
    if p.exists():
        folder=ROOT/'snapshots'; folder.mkdir(exist_ok=True)
        (folder/f'{p.stem}-{NOW:%Y%m%dT%H%M%S}.json').write_text(p.read_text())
    tmp=p.with_suffix('.tmp'); tmp.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n'); tmp.replace(p)
def run(rows,ids):
    if not rows or not {'player','pos','value_1qb','draft_year','fp_id','ecr_1qb','scrape_date'}<=rows[0].keys(): raise ValueError('Unexpected values schema')
    # Normalize DynastyProcess player ID column names.
    for row in ids:
        if 'fantasypros_id' in row:
            row['fp_id'] = row['fantasypros_id']

    if not ids or not {'fp_id','sleeper_id'}<=ids[0].keys(): raise ValueError('Unexpected ID schema')
    mapping={}
    for r in ids:
        f,s=ident(r['fp_id']),ident(r['sleeper_id'])
        if f and s.isdigit(): mapping.setdefault(f,set()).add(s)
    path=ROOT/'dynastyprocess.json'; old=read(path); prior={r['key']:r for r in old.get('players',[])}; players=[]; picks=[]; seen=set()
    for r in rows:
        value=num(r['value_1qb']); name=r['player'].strip(); pos=r['pos'].strip().upper(); fp=ident(r['fp_id']); rank=num(r['ecr_1qb'])
        if not name or value is None: continue
        if pos in ('QB','RB','WR','TE'):
            key=fp or name+'|'+pos
            if key in seen: raise ValueError('Duplicate player '+key)
            seen.add(key); matches=mapping.get(fp,set()); year=num(r['draft_year']); prev=prior.get(key,{})
            players.append(dict(key=key,id=next(iter(matches)) if len(matches)==1 else None,name=name,pos=pos,value=value,rank=rank,previous_rank=prev.get('previous_rank') if prev.get('rank')==rank else prev.get('rank'),year=int(year) if year else None,team=r.get('team')))
        elif pos=='PICK' or re.search(r'\b20\d\d\b',name): picks.append(dict(name=name,value=value))
    if len(players)<max(100,len(prior)*.7) or len(picks)<max(3,len(old.get('picks',[]))*.7): raise ValueError('Coverage too low; retaining previous dataset')
    dates=sorted({r['scrape_date'] for r in rows if r['scrape_date']}); source_date=dates[-1] if dates else None
    if not source_date: raise ValueError('Missing source date')
    if old.get('source_date','')>source_date: raise ValueError('Older upstream snapshot')
    out=dict(source='DynastyProcess / FantasyPros',source_date=source_date,retrieved=STAMP,scale=max(r['value'] for r in players),players=players,picks=picks)
    boards=[]; upcoming=NOW.year+(NOW.month>=8)
    for y in range(upcoming-1,upcoming+3):
        p=ROOT/f'rookies-{y}.json'; prev=read(p); oldrows={r['id']:r for r in prev.get('prospects',[])}; ranked=sorted((r for r in players if r['year']==y and r['rank'] is not None),key=lambda r:r['rank']); prospects=[]
        for i,r in enumerate(ranked,1):
            key='dp:'+r['key']; before=oldrows.get(key,{})
            prospects.append(dict(id=key,name=r['name'],pos=r['pos'],rank=i,previous_rank=before.get('previous_rank') if before.get('rank')==i else before.get('rank'),source_count=1,sources={'DynastyProcess / FantasyPros':r['rank']},sleeper_id=r['id'],nfl_team=r['team']))
        if not prospects:
            if not p.exists(): boards.append((p,dict(year=y,status='Awaiting upstream draft class coverage',prospects=[])))
            continue
        if prev.get('source')=='DynastyProcess' and len(prospects)<len(oldrows)*.7: raise ValueError('Rookie coverage fell sharply')
        boards.append((p,dict(year=y,source='DynastyProcess',status='FantasyPros-derived rank within upstream draft year; eligibility not independently verified',updated=source_date,prospects=prospects)))
    publish(path,out,lambda x:{k:v for k,v in x.items() if k!='retrieved'})
    for p,b in boards: publish(p,b,lambda x:x)
    print(f'Validated {len(players)} players, {len(picks)} picks; upstream {source_date}')
if __name__=='__main__': run(fetch('values.csv'),fetch('db_playerids.csv'))
