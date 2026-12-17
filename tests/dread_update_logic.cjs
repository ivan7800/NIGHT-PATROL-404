/* Logic-only VM test. A stub DOM/canvas does not establish visual/browser correctness. */
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const root=path.resolve(__dirname,'..'),data=fs.readFileSync(path.join(root,'index.html'),'utf8').split('<script>')[1].split('</script>')[0];
const dom=new Map(),storage=new Map();
function obj(){let x=new Proxy(function(){return x},{get(o,p){if(p==='then'||p==='audioContext')return; if(p===Symbol.iterator)return function*(){}; if(p==='getContext')return a=>a==='webgl'?null:x;if(p==='createElement')return obj;if(p==='getElementById')return id=>{if(!dom.has(id))dom.set(id,obj());return dom.get(id)}; if(p in o)return o[p];if(p==='clientWidth')return 960;if(p==='clientHeight')return 540;if(p==='data')return new Uint8Array(64*64*4);return x}});return x}
const context={document:obj(),window:obj(),localStorage:{getItem:k=>storage.get(k)||null,setItem:(k,v)=>storage.set(k,v)},location:{search:'?renderer=canvas',protocol:'file:'},navigator:{},performance,matchMedia:()=>({matches:false}),requestAnimationFrame:()=>{},URLSearchParams,console,Blob,Image:obj(),setTimeout,clearTimeout,assert};
vm.createContext(context);vm.runInContext(data,context);
const result=vm.runInContext(`
sessionKind='campaign';let s=normalizeCampaign(fresh());state=s;
let d=s.director.dread,o=d.omens,starts=0;
assert.equal(o.wait,14);
const score=s.score,sanity=s.sanity;
for(let i=0;i<13;i++)assert.equal(advanceOmen(s,1,0),'');
assert.equal(advanceOmen(s,1,0),'start');assert.equal(o.active.kind,0);starts++;
advanceOmen(s,1,0);assert(omenCue(s).gain>0&&omenCue(s).caption.includes('última llamada'));
for(let i=0;i<7;i++)advanceOmen(s,1,0);assert.equal(o.active,null);assert(o.wait>=38);
for(let i=0;i<30;i++)assert.equal(advanceOmen(s,1,0),'');
s.x=0;s.z=-240;s.yaw=0;s.driving=true;o.wait=0;
assert.equal(advanceOmen(s,.1,.4),'start');assert.equal(o.active.kind,1);starts++;assert(omenSprites(s).length===1);
let a=o.active;s.yaw=Math.atan2(a.x-s.x,a.z-s.z);lights=true;assert.equal(advanceOmen(s,.5,0),'end');assert(!omenSprites(s).length);lights=false;
s.yaw=0;o.wait=0;assert.equal(advanceOmen(s,.1,.4),'start');assert.equal(o.active.kind,2);starts++;assert(omenMirror(s));assert(rearTraffic(s).some(v=>v.phantom));
s.yaw=Math.PI;assert.equal(advanceOmen(s,.1,0),'end');assert(!rearTraffic(s).some(v=>v.phantom));
s.yaw=0;o.wait=0;assert.equal(advanceOmen(s,.1,.4),'start');assert.equal(o.active.kind,4);starts++;assert.equal(omenSprites(s).length,2);
assert(omenSprites(s).every(v=>ART.cells[v.name]&&!blocked(v.x,v.z,.32)));
s.operations.active={kind:0};assert.equal(advanceOmen(s,.1,.4),'end');assert(!omenSprites(s).length);s.operations.active=null;
let q=COUNTY_INTERIORS[0];s.x=q.x;s.z=q.z;s.driving=false;o.wait=0;assert.equal(advanceOmen(s,.1,0),'start');assert.equal(o.active.kind,3);starts++;assert.equal(omenSprites(s).length,0);
assert.equal(s.score,score);assert.equal(s.sanity,sanity);assert.equal(new Set(o.history.map(v=>v.kind)).size,5);
const restored=normalizeCampaign(JSON.parse(JSON.stringify(s)));assert.equal(restored.director.dread.omens.active,null);assert.equal(restored.director.dread.omens.history.length,5);assert.equal(restored.director.dread.omens.wait,o.wait);
assert(dreadArchive(restored).includes('SEÑALES SIN CONTRASTAR'));
let invalid=restoreOmens({wait:-99,history:[{},null,{kind:999,zone:0,night:1}],active:{kind:1}});assert.equal(invalid.wait,0);assert.equal(invalid.history.length,0);assert.equal(invalid.active,null);
let legacy=restoreOmens();assert.equal(legacy.wait,14);
let denied=0;for(let change of [{sanity:25},{encounter:{}},{nightmare:{active:{}}},{loopActive:true},{operations:{active:{}}},{cosmic:{active:{}}}]){
 let copy=normalizeCampaign(fresh());copy.director.dread.omens.wait=0;Object.assign(copy,change);assert.equal(advanceOmen(copy,.5,.5),'');assert.equal(copy.director.dread.omens.active,null);denied++;
}
sessionKind='tutorial';let t=normalizeCampaign(fresh());t.director.dread.omens.wait=0;assert.equal(advanceOmen(t,1,1),'');denied++;
({starts,denied,history:restored.director.dread.omens.history.length,firstEligibleSeconds:14,atlas:Object.keys(ART.cells).length})
`,context);console.log(JSON.stringify(result));
