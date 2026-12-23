'use strict';
function csvCell(value) {
  let text=String(value??'');
  if(typeof value==='string' && (/^\s*[=+\-@]/.test(text)||/^[\t\r\n]/.test(text))) text="'"+text;
  return '"'+text.replaceAll('"','""')+'"';
}
async function readImport(file) {
  if(!file || file.size>5_000_000) throw Error('Select a file no larger than 5 MB');
  return file.text();
}
async function boundedJSON(res,limit) {
  const reader=res.body.getReader(); let size=0; const decoder=new TextDecoder(); let text='';
  try { while(true){const {done,value}=await reader.read();if(done)break;size+=value.byteLength;if(size>limit)throw Error('Response exceeds size limit');text+=decoder.decode(value,{stream:true});}return JSON.parse(text+decoder.decode()); }
  finally { await reader.cancel(); }
}
function validWeights(x){return Array.isArray(x)&&x.length===3&&x.every(v=>typeof v==='number'&&Number.isFinite(v)&&v>=0&&v<=100)?x:[60,25,15];}
function safeHash(x){try{return decodeURIComponent(x)}catch{return '';}}
function validateProvider(x){
  const num=v=>typeof v==='number'&&Number.isFinite(v)&&v>=0&&v<=1e6;
  const name=v=>typeof v==='string'&&v.length>0&&v.length<=256;
  if(!x||!Array.isArray(x.players)||x.players.length<100||x.players.length>10000||!Array.isArray(x.picks)||x.picks.length>1000||!num(x.scale)||x.scale===0)throw Error('Invalid provider dataset');
  const keys=new Set(),ids=new Set();
  for(const r of x.players){if(!r||!name(r.key)||keys.has(r.key)||!name(r.name)||!['QB','RB','WR','TE'].includes(r.pos)||!num(r.value)|| (r.id!=null&&(!/^\d{1,20}$/.test(r.id)||ids.has(String(r.id))))|| (r.rank!=null&&!num(r.rank)))throw Error('Invalid or duplicate provider player');keys.add(r.key);if(r.id!=null)ids.add(String(r.id));}
  for(const r of x.picks)if(!r||!name(r.name)||!num(r.value))throw Error('Invalid provider pick');
  return x;
}
function sameLeagueRequest(requested,selected,returned){return String(requested)===String(selected).trim()&&String(requested)===String(returned)}
function validTradeWeights(w){return Array.isArray(w)&&w.length===4&&w.every(v=>typeof v==='number'&&Number.isFinite(v)&&v>=0&&v<=100)}
function leagueCompatibility(l,count){const slots=l.roster_positions||[],sc=l.scoring_settings||{};const ok=count===10&&slots.filter(x=>x==='QB').length===1&&!slots.includes('SUPER_FLEX')&&sc.rec===0.5&&Number(l.settings?.type)===2;return ok?'':'Warning: league format differs from or cannot be verified against 10-team single-QB half-PPR dynasty values. ';}
if(typeof module!=='undefined')module.exports={csvCell,readImport,boundedJSON,validWeights,safeHash,validateProvider,sameLeagueRequest,validTradeWeights,leagueCompatibility};
