function matchProviderPlayer(r,ids,names,norm){
  if(r.id){const exact=ids.get(String(r.id));if(exact){if(exact.pos!==r.pos)throw Error('Provider position conflict for '+r.id);return exact}return null}
  return names.get(norm(r.name)+'|'+r.pos)||null;
}
function assertUniqueAssets(rows){const seen=new Set();for(const r of rows){const id=String(r.id);if(seen.has(id))throw Error('Duplicate asset ID: '+id);seen.add(id)}}
function valuationEvidence(r,keys,scales,weights){const values=keys.flatMap((k,i)=>weights[i]>0&&Number.isFinite(r[k])&&scales[i]>0?[100*r[k]/scales[i]]:[]);return values.length<2?`${values.length} sources · agreement unavailable`:`${values.length} sources · spread ${(Math.max(...values)-Math.min(...values)).toFixed(1)} pts`}
if(typeof module!=='undefined')module.exports={matchProviderPlayer,assertUniqueAssets,valuationEvidence};
