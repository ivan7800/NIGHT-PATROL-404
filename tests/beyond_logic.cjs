/* Logic-only VM test. A stub DOM/canvas does not establish visual/browser correctness. */
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const root=path.resolve(__dirname,'..'),data=fs.readFileSync(path.join(root,'index.html'),'utf8').split('<script>')[1].split('</script>')[0];
const dom=new Map(),storage=new Map();
function obj(){let x=new Proxy(function(){return x},{get(o,p){if(p==='then'||p==='audioContext')return; if(p===Symbol.iterator)return function*(){}; if(p==='getContext')return a=>a==='webgl'?null:x;if(p==='createElement')return obj;if(p==='getElementById')return id=>{if(!dom.has(id))dom.set(id,obj());return dom.get(id)}; if(p in o)return o[p];if(p==='clientWidth')return 960;if(p==='clientHeight')return 540;if(p==='data')return new Uint8Array(64*64*4);return x}});return x}
const context={document:obj(),window:obj(),localStorage:{getItem:k=>storage.get(k)||null,setItem:(k,v)=>storage.set(k,v)},location:{search:'?renderer=canvas',protocol:'file:'},navigator:{},performance,matchMedia:()=>({matches:false}),requestAnimationFrame:()=>{},URLSearchParams,console,Blob,Image:obj(),setTimeout,clearTimeout,assert};
vm.createContext(context);vm.runInContext(data,context);
const result=vm.runInContext(`
 let captures;dialog=(title,body,buttons)=>{mode='menu';captures=buttons};
 let outcomes=0,stops=0,migrations=0;
 for(let i=0;i<BEYOND_CASES.length;i++)for(const verified of [false,true]){
  sessionKind='free';state=normalizeCampaign(fresh());state.beyond.target=i;
  function travel(){let p=beyondGoal(state);assert(p);assert(!blocked(p.x,p.z,.32));state.x=p.x;state.z=p.z;state.driving=false;mode='play';stops++}
  travel();openBeyondScene();captures[0][1]();assert.equal(state.beyond.arcs[i].step,1);
  travel();state.gear='flashlight';openBeyondScene();assert.equal(beyondRecording,null);
  state.gear='recorder';openBeyondScene();assert(beyondRecording);tickBeyond(.05,.08);assert.equal(beyondRecording,null);
  openBeyondScene();for(let j=0;j<61;j++)tickBeyond(.05,0);assert.equal(state.beyond.arcs[i].step,2);
  travel();openBeyondScene();captures[verified?BEYOND_CASES[i].correct:1-BEYOND_CASES[i].correct][1]();
  assert.equal(state.beyond.arcs[i].verified,verified);assert.equal(state.score,0);assert.equal(state.beyond.target,-1);
  let t=parseBackup(backupText(state));assert.equal(t.beyond.arcs[i].verified,verified);assert(beyondEpilogue(t).includes(verified?BEYOND_CASES[i].good:BEYOND_CASES[i].bad));outcomes++
 }
 for(const p of BEYOND_STATIONS)for(const driving of [false,true]){
  let s=fresh();s.driving=driving;s.x=s.cx=p.x;s.z=s.cz=p.z-1.45;assert(blocked(s.x,s.z,driving?1:.32));
  let t=parseBackup(backupText(s));assert(!blocked(t.x,t.z,driving?1:.32));assert(!blocked(t.cx,t.cz,1));
  assert(dist(s.x,s.z,t.x,t.z)<=4);let u=parseBackup(backupText(t));assert.equal(u.x,t.x);assert.equal(u.z,t.z);assert.equal(u.cx,t.cx);assert.equal(u.cz,t.cz);migrations++
 }
 sessionKind='campaign';state=normalizeCampaign(fresh());state.beyond.arcs[0]={step:3,verified:true};resolve(missions[0][7]);assert.equal(state.beyond.arcs[0].verified,true);
 assert.equal(state.n,1);assert.equal(state.score,1);
 assert.equal(Object.keys(ART.cells).length,256);assert.equal(new Set(Object.values(ART.cells).map(c=>c.join(','))).size,256);
 ({outcomes,stops,migrations,atlas:256,nightTransition:true})
`,context);
console.log(JSON.stringify(result));
