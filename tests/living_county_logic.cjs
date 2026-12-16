/* Logic-only VM test. A stub DOM/canvas does not establish visual/browser correctness. */
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const root=path.resolve(__dirname,'..'),data=fs.readFileSync(path.join(root,'index.html'),'utf8').split('<script>')[1].split('</script>')[0];
const dom=new Map(),storage=new Map();
function obj(){let x=new Proxy(function(){return x},{get(o,p){if(p==='then'||p==='audioContext')return; if(p===Symbol.iterator)return function*(){}; if(p==='getContext')return a=>a==='webgl'?null:x;if(p==='createElement')return obj;if(p==='getElementById')return id=>{if(!dom.has(id))dom.set(id,obj());return dom.get(id)}; if(p in o)return o[p];if(p==='clientWidth')return 960;if(p==='clientHeight')return 540;if(p==='data')return new Uint8Array(64*64*4);return x}});return x}
const context={document:obj(),window:obj(),localStorage:{getItem:k=>storage.get(k)||null,setItem:(k,v)=>storage.set(k,v)},location:{search:'?renderer=canvas',protocol:'file:'},navigator:{},performance,matchMedia:()=>({matches:false}),requestAnimationFrame:()=>{},URLSearchParams,console,Blob,Image:obj(),setTimeout,clearTimeout,assert};
vm.createContext(context);vm.runInContext(data,context);
const result=vm.runInContext(`
sessionKind='campaign';
let paths=0, cases=0, migrations=0, outcomes=0, routineSamples=0;
for(const id of [3,4]){
 let s=normalizeCampaign(fresh()),p=COUNTY_INTERIORS[id+6],d=interiorDoor(p),a=shelterPoint(id,0),b=shelterPoint(id,1);
 state=s;s.driving=false;s.x=d.x;s.z=d.z+1;
 assert(!blocked(s.x,s.z,.32));
 for(let z=a.z;z<=d.z+1;z+=.1){assert(!blocked(p.x,z,.32));paths++}
 for(let x=b.x;x<=p.x;x+=.1){assert(!blocked(x,b.z,.32));paths++}
 assert(blocked(p.x+2,p.z,.32));
 assert.equal(advanceCosmic(s,.05,s.x,s.z,0),'discover:'+id);
 assert(cosmicStart(s,id));assert(!recordCosmic(s));
 Object.assign(s,a);assert(recordCosmic(s));assert.equal(s.cosmic.active.step,1);assert(!recordCosmic(s));
 Object.assign(s,b);
 if(id===3){
  s.gear='flashlight';s.yaw=Math.PI/2;for(let i=0;i<100;i++)advanceCosmic(s,.05,s.x,s.z,0);assert.equal(s.cosmic.active.progress,0);
  s.gear='recorder';s.yaw=0;advanceCosmic(s,.1,s.x,s.z,0);assert.equal(s.cosmic.active.progress,0);
  s.yaw=Math.PI/2;advanceCosmic(s,.1,s.x,s.z,0);assert(s.cosmic.active.progress>0);advanceCosmic(s,.05,s.x,s.z,.05);assert.equal(s.cosmic.active.progress,0);
  for(let i=0;i<82;i++)advanceCosmic(s,.05,s.x,s.z,0);
 }else assert(recordCosmic(s));
 assert(s.cosmic.done.includes(id));assert.equal(s.cosmic.active,null);assert.equal(s.score,0);
 let t=parseBackup(backupText(s));assert(t.cosmic.done.includes(id));assert(shelterEpilogue(t).includes(COSMIC_CASES[id].title));cases++;
 for(const driving of [false,true]){
  let q=fresh();q.driving=driving;q.x=q.cx=p.x+2;q.z=q.cz=p.z;
  assert(blocked(q.x,q.z,driving?1:.32));let t=parseBackup(backupText(q)),u=parseBackup(backupText(t));assert(!blocked(t.x,t.z,driving?1:.32));assert(!blocked(t.cx,t.cz,1));assert.equal(t.x,u.x);assert.equal(t.z,u.z);assert.equal(t.cx,u.cx);assert.equal(t.cz,u.cz);migrations++;
 }
}
for(const p of RESIDENT_STORIES.flatMap(v=>v.people))for(let night=1;night<=4;night++){
 let s=normalizeCampaign(fresh());s.n=night-1;
 let moved=false;for(let t=0;t<=135;t+=1){s.worldTime=t;let g=residentRoutine(s,p);assert(!blocked(g.x,g.z,.32));assert(dist(g.x,g.z,p.x,p.z)<=6.0001);if(dist(g.x,g.z,p.x,p.z)>1)moved=true;routineSamples++}assert(moved,p.name)
}
for(let i=0;i<RESIDENT_STORIES.length;i++)for(let outcome=0;outcome<3;outcome++){
 let s=normalizeCampaign(fresh());let p=RESIDENT_STORIES[i];s.n=p.unlock+2;s.worldTime=80;s.residents.arcs[i]={step:3,choice:outcome===0?0:1,copy:outcome===2?1:0,first:p.unlock,second:p.unlock+1,last:p.unlock+2};
 let a=residentAftermath(s,i);assert(a);assert.equal(a.outcome,outcome);assert.equal(a.text,[p.good,p.mixed,p.bad][outcome]);s.driving=false;Object.assign(s,{x:a.x,z:a.z});assert.equal(residentAftermathNear(s),i);assert(residentSprites(s).some(v=>v.x===a.x&&v.z===a.z));assert.equal(s.score,0);outcomes++;
}
assert(residentRoutes.size<=24);
({paths,cases,migrations,outcomes,routineSamples,cacheSize:residentRoutes.size})
`,context);
console.log(JSON.stringify(result));
