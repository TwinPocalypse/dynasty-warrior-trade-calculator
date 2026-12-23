"""Cache current FantasyCalc values; request reservation is persisted by CI before fetch."""
import json, datetime as dt, urllib.request, re, math
from update_rookies import ROOT, read, publish, NOW, STAMP, num, bounded_read
URL='https://api.fantasycalc.com/values/current?isDynasty=true&numQbs=1&numTeams=10&ppr=0.5'
def normalize(rows):
    if not isinstance(rows,list) or len(rows)>10000: raise ValueError("Invalid response records")
    players=[]; picks=[]; seen=set()
    for row in rows:
        p=row['player']; name=p['name']; pos=str(p.get('position','')).upper(); v=num(row['value'])
        if v is None or not name: continue
        if pos in ('QB','RB','WR','TE'):
            key=str(p['id']); sid=str(p.get('sleeperId') or ''); year=num(p.get('draftYear'))
            if key in seen: raise ValueError('Duplicate FantasyCalc ID')
            seen.add(key); players.append(dict(key=key,id=sid if sid.isdigit() else None,name=name,pos=pos,value=v,rank=num(row.get('overallRank')),year=int(year) if year else None,team=p.get('maybeTeam'),trend=row.get('trend30Day')))
        elif pos=='PICK' or re.search(r'20\d\d',name): picks.append(dict(name=name,value=v))
    old=read(ROOT/'fantasycalc.json')
    if len(players)<max(100,len(old.get('players',[]))*.7) or len(picks)<max(3,len(old.get('picks',[]))*.7): raise ValueError('FantasyCalc coverage too low')
    return dict(source='FantasyCalc',retrieved=STAMP,source_date=None,scale=max(p['value'] for p in players),players=players,picks=picks)
def merge():
    dp=read(ROOT/'dynastyprocess.json'); fc=read(ROOT/'fantasycalc.json'); upcoming=NOW.year+(NOW.month>=8)
    def key(p): return re.sub(r'[^a-z0-9]','',p['name'].lower())+'|'+p['pos']
    for year in range(upcoming-1,upcoming+3):
        path=ROOT/f'rookies-{year}.json'; old=read(path); merged={}
        for label,src in [('DynastyProcess / FantasyPros',dp),('FantasyCalc',fc)]:
            group=sorted((p for p in src.get('players',[]) if p.get('year')==year and p.get('rank') is not None),key=lambda p:p['rank'])
            for i,p in enumerate(group,1):
                k=key(p); r=merged.setdefault(k,dict(id='consensus:'+k,name=p['name'],pos=p['pos'],sleeper_id=p.get('id'),nfl_team=p.get('team'),sources={}))
                if r['sleeper_id'] and p.get('id') and r['sleeper_id']!=p['id']: raise ValueError('Conflicting rookie IDs '+k)
                r['sleeper_id']=r['sleeper_id'] or p.get('id'); r['sources'][label]=i
        if not merged: continue
        ranked=sorted(merged.values(),key=lambda r:(sum(r['sources'].values())/len(r['sources']),r['name']))
        prev={key(r):r for r in old.get('prospects',[])}
        for i,r in enumerate(ranked,1):
            before=prev.get(key(r),{}); r.update(rank=i,source_count=len(r['sources']),previous_rank=before.get('previous_rank') if before.get('rank')==i else before.get('rank'))
        publish(path,dict(year=year,source='Combined',status='Mean within-class source ranks; explicit draft years only',updated=max(dp.get('source_date') or '',fc.get('retrieved') or ''),prospects=ranked),lambda x:x)
if __name__=='__main__':
    import sys
    if '--merge-only' not in sys.argv:
        with urllib.request.urlopen(urllib.request.Request(URL,headers={'User-Agent':'DynastyWarrior/4.3.3'}),timeout=45) as f: rows=json.loads(bounded_read(f))
        out=normalize(rows); publish(ROOT/'fantasycalc.json',out,lambda x:x)
    merge()
