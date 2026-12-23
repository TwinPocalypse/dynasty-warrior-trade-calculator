'use strict';
const minute=60000;
function matchupTTL(league,state,week){
  const season=Number(league.season), current=Number(state?.season), w=Number(state?.week);
  if(!state||!Number.isFinite(current))return 5*minute;
  if(season<current)return 1440*minute;
  if(season===current&&state.season_type==='regular'&&week<w-1)return 1440*minute;
  if(season===current&&state.season_type==='post'&&week<18)return 60*minute;
  return 5*minute;
}
function createRequestCache(fetcher,now=Date.now){
  const entries=new Map(),pending=new Map(),failures=new Map();
  const stats={requests:0,hits:0,joined:0,failures:0,backoff:0};
  async function read(path,{ttl=0,force=false,validate=()=>true}={}){
    if(pending.has(path)){stats.joined++;return pending.get(path)}
    const old=entries.get(path), failure=failures.get(path);
    if(!force&&old&&now()-old.time<ttl){stats.hits++;return old.value}
    if(failure&&now()<failure.until){stats.backoff++;throw Error('Retry backoff active')}
    const task=Promise.resolve().then(async()=>{stats.requests++;try{const value=await fetcher(path);if(!validate(value))throw Error('Invalid response');if(ttl>0)entries.set(path,{value,time:now()});failures.delete(path);return value}catch(e){stats.failures++;const count=(failure?.count||0)+1;failures.set(path,{count,until:now()+Math.min(300000,5000*2**Math.min(count-1,6))});throw e}finally{pending.delete(path)}});
    pending.set(path,task);return task;
  }
  return {read,stats};
}
function validMatchupRows(rows,rosters,regular){return Array.isArray(rows)&&rows.length>0&&new Set(rows.map(r=>r.roster_id)).size===rows.length&&rows.every(r=>rosters.some(x=>x.roster_id===r.roster_id)&&Number.isFinite(r.points))&&(!regular||(rows.length===rosters.length&&rows.every(r=>r.matchup_id!=null&&rows.filter(x=>x.matchup_id===r.matchup_id).length===2)));}
if(typeof module!=='undefined')module.exports={matchupTTL,createRequestCache,validMatchupRows};
