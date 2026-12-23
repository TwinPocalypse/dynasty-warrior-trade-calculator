const test=require('node:test'),assert=require('node:assert/strict');const {seasonWeeks,scoreMedian,alternateBracket}=require('../js/season.js');
const rows=[1,2,3,4].map((id,i)=>({roster_id:id,matchup_id:i<2?1:2,points:id*10}));const x={league:{season:2026},nflState:{season:2026,season_type:'regular',week:17},rosters:rows,regWeeks:15,postEnd:17,schedule:{15:rows,16:rows},postseason:{15:rows,16:rows,17:rows}};
test('phase isolation and unfinished final',()=>{assert.deepEqual(seasonWeeks(x,'regular').map(a=>a[0]),['15']);assert.deepEqual(seasonWeeks(x,'post').map(a=>a[0]),['16'])});
test('median requires all teams',()=>{assert.equal(scoreMedian(rows,[1,2,3,4]),25);assert.equal(scoreMedian(rows.slice(1),[1,2,3,4]),null)});
test('alternate bracket waits for final',()=>{assert.equal(alternateBracket([1,2,3,4],seasonWeeks(x,'post'),16).champion,null);assert.equal(alternateBracket([1,2,3,4],[['16',rows],['17',rows]],16).champion,4)});
test('missing and tied scores do not invent winners',()=>{assert.equal(alternateBracket([1,2,3,4],[['16',rows.slice(1)]],16).games[0].winner,null);assert.equal(alternateBracket([1,2,3,4],[['16',rows.map(r=>({...r,points:10}))]],16).games[0].winner,null)});
test('duplicate roster invalidates week',()=>{assert.equal(seasonWeeks({...x,schedule:{15:[rows[0],rows[0],rows[2],rows[3]]}},'regular').length,0)});
