const {test}=require('node:test');const assert=require('node:assert/strict');const s=require('../js/security.js');
test('CSV formulas and quotes',()=>{for(const x of ['=1',' +1','-1','@SUM(A1)','\tfoo'])assert.ok(s.csvCell(x).startsWith('"\''));assert.equal(s.csvCell(-1),'"-1"');assert.equal(s.csvCell('a"b'),'"a""b"')});
test('malformed hash and weights',()=>{assert.equal(s.safeHash('%zz'),'');assert.deepEqual(s.validWeights(['bad',25,15]),[60,25,15])});
test('oversized imports',async()=>{await assert.rejects(s.readImport({size:5000001}));});
test('provider validation',()=>{let x={scale:100,players:Array.from({length:100},(_,i)=>({key:String(i),id:String(i),name:'Player '+i,pos:'RB',value:100})),picks:[]};assert.equal(s.validateProvider(x),x);x.players[0].value='<img>';assert.throws(()=>s.validateProvider(x));x.players[0].value=100;x.players[0].id='1';assert.throws(()=>s.validateProvider(x))});
test('bounded response',async()=>{await assert.rejects(s.boundedJSON(new Response('123456'),5));assert.deepEqual(await s.boundedJSON(new Response('{}'),5),{})});

test('league request identity',()=>{assert.ok(s.sameLeagueRequest('123','123','123'));assert.ok(!s.sameLeagueRequest('123','456','123'));assert.ok(!s.sameLeagueRequest('123','123','456'))});
test('shared weights',()=>{assert.ok(s.validTradeWeights([25,25,25,25]));assert.ok(!s.validTradeWeights([25,25,25,Infinity]));assert.ok(!s.validTradeWeights(['25',25,25,25]))});
test('league compatibility',()=>{let l={roster_positions:['QB','FLEX'],scoring_settings:{rec:0.5},settings:{type:2}};assert.equal(s.leagueCompatibility(l,10),'');assert.match(s.leagueCompatibility(l,12),/Warning/);l.roster_positions.push('SUPER_FLEX');assert.match(s.leagueCompatibility(l,10),/Warning/)});
