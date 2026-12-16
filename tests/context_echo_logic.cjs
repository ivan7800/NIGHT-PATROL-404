/* Logic-only VM test. A stub DOM/canvas does not establish visual/browser correctness. */
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const root=path.resolve(__dirname,'..'),data=fs.readFileSync(path.join(root,'index.html'),'utf8').split('<script>')[1].split('</script>')[0];
const dom=new Map(),storage=new Map();
function obj(){let x=new Proxy(function(){return x},{get(o,p){if(p==='then'||p==='audioContext')return; if(p===Symbol.iterator)return function*(){}; if(p==='getContext')return a=>a==='webgl'?null:x;if(p==='createElement')return obj;if(p==='getElementById')return id=>{if(!dom.has(id))dom.set(id,obj());return dom.get(id)}; if(p in o)return o[p];if(p==='clientWidth')return 960;if(p==='clientHeight')return 540;if(p==='data')return new Uint8Array(64*64*4);return x}});return x}
const context={document:obj(),window:obj(),localStorage:{getItem:k=>storage.get(k)||null,setItem:(k,v)=>storage.set(k,v)},location:{search:'?renderer=canvas',protocol:'file:'},navigator:{},performance,matchMedia:()=>({matches:false}),requestAnimationFrame:()=>{},URLSearchParams,console,Blob,Image:obj(),setTimeout,clearTimeout,assert};
vm.createContext(context);vm.runInContext(data,context);
const result=vm.runInContext(`
sessionKind='campaign';let contexts=0,records=0,exits=0,migrations=0;
function enable(s,i){
 s.beastLog.push(i);if(i===1)s.otherStudies[1]=2;if(i===2)s.cosmic.done.push(3);if(i===5)s.operations.fieldResults[0]=2;if(i===7)s.otherStudies[0]=2
}
for(const f of CONTEXT_FORMS){
 let s=normalizeCampaign(fresh());state=s;let p=nightmareAnchor(f.i),a;
 s.driving=false;s.x=p.x;s.z=p.z+18;s.yaw=Math.PI;s.nightmare.cooldown=0;
 assert(!blocked(s.x,s.z,.32)&&creatureClear(s,p));assert(!advanceNightmare(s,.1));s.beastLog.push(f.i);assert(!advanceNightmare(s,.1));s.beastLog=[];
 enable(s,f.i);s.nightmare.target=f.i;assert(nightmareGoal(s));assert.equal(advanceNightmare(s,.1),'start:'+f.i);contexts++;
 a=s.nightmare.active;s.yaw=Math.atan2(a.x-s.x,a.z-s.z);
 if(f.i===1){s.flashlight=true;assert.equal(nightmareSprites(s).length,0);advanceNightmare(s,.1);assert.equal(a.seen,0);s.flashlight=false}
 if(f.i===2||f.i===5){s.gear='flashlight';advanceNightmare(s,.1);assert.equal(a.seen,0);if(f.i===5)assert.equal(nightmareSprites(s).length,0);s.gear=f.i===2?'recorder':'emf'}
 if(f.i===7){for(let j=0;j<20;j++)advanceNightmare(s,.05);assert.equal(a.phase,0);s.yaw=0;for(let j=0;j<41;j++)advanceNightmare(s,.05);assert.equal(a.phase,1);s.yaw=Math.PI}
 assert(nightmareSprites(s).length>=3);assert(nightmareSprites(s).every(o=>ART.cells[o.name]&&!blocked(o.x,o.z,.32)));
 advanceNightmare(s,.1);assert(a.seen>0);
 s.x+=.1;advanceNightmare(s,.025);assert.equal(a.seen,0);s.x-=.1;advanceNightmare(s,.05);advanceNightmare(s,.05);assert(a.seen>0);
 let t=parseBackup(backupText(s));assert.equal(t.nightmare.active.seen,0);assert.equal(t.nightmare.active.i,f.i);assert.equal(t.nightmare.active.phase,a.phase);migrations++;
 let previous=s.sanity;for(let j=0;j<62;j++)advanceNightmare(s,.05);
 assert(s.nightmare.log.includes(f.i));assert.equal(s.nightmare.target,-1);assert.equal(s.sanity,previous);assert.equal(s.score,0);assert(contextEchoEpilogue(s).includes(f.title));records++;
 let q=normalizeCampaign(fresh());state=q;q.driving=false;q.x=p.x;q.z=p.z+18;q.yaw=Math.PI;q.nightmare.cooldown=0;enable(q,f.i);assert(advanceNightmare(q,.1));q.driving=true;assert.equal(advanceNightmare(q,.1),'end');assert(!q.nightmare.log.includes(f.i));exits++;
}
state=normalizeCampaign(fresh());enable(state,2);state.nightmare.log=[2];resolve(missions[0][7]);assert(state.nightmare.log.includes(2));assert(contextEchoEpilogue(state).includes(CONTEXT_FORMS[1].title));
({contexts,records,exits,migrations,nightPersistence:true,atlas:Object.keys(ART.cells).length})
`,context);console.log(JSON.stringify(result));
