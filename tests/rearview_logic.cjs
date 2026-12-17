/* Logic-only VM test. A stub DOM/canvas does not establish visual/browser correctness. */
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const root=path.resolve(__dirname,'..'),data=fs.readFileSync(path.join(root,'index.html'),'utf8').split('<script>')[1].split('</script>')[0];
const dom=new Map(),storage=new Map();
function obj(){let x=new Proxy(function(){return x},{get(o,p){if(p==='then'||p==='audioContext')return; if(p===Symbol.iterator)return function*(){}; if(p==='getContext')return a=>a==='webgl'?null:x;if(p==='createElement')return obj;if(p==='getElementById')return id=>{if(!dom.has(id))dom.set(id,obj());return dom.get(id)}; if(p in o)return o[p];if(p==='clientWidth')return 960;if(p==='clientHeight')return 540;if(p==='data')return new Uint8Array(64*64*4);return x}});return x}
const context={document:obj(),window:obj(),localStorage:{getItem:k=>storage.get(k)||null,setItem:(k,v)=>storage.set(k,v)},location:{search:'?renderer=canvas',protocol:'file:'},navigator:{},performance,matchMedia:()=>({matches:false}),requestAnimationFrame:()=>{},URLSearchParams,console,Blob,Image:obj(),setTimeout,clearTimeout,assert};
vm.createContext(context);vm.runInContext(data,context);
const result=vm.runInContext(`
sessionKind='campaign';const s=normalizeCampaign(fresh());state=s;
s.x=0;s.z=-240;s.yaw=0;s.driving=true;
assert.equal(rearProjection(s,0,-230),null);
const p=rearProjection(s,0,-260);assert.equal(p.depth,20);assert.equal(p.x,96);
assert(rearProjection(s,2,-260).x>96);assert(rearProjection(s,-2,-260).x<96);
assert.equal(rearGround(s,96,44).surface,'paved');assert.equal(rearGround(s,180,44).surface,'field');
s.director.dread.omens.active={kind:2,x:0,z:-260,yaw:0,side:1,age:0,look:0};
let far=rearTraffic(s).find(v=>v.phantom);assert(far&&far.depth>23);
s.director.dread.omens.active.age=9;
let near=rearTraffic(s).find(v=>v.phantom);assert(near&&near.depth===7&&near.scale>far.scale*3);
const snapshot=JSON.stringify(s);drawRearScene(document.createElement('canvas').getContext('2d'),s);
assert.equal(JSON.stringify(s),snapshot);assert(rearScenery(s).length<=28);
s.yaw=Math.PI;assert(!rearTraffic(s).some(v=>v.phantom));
s.driving=false;assert(!omenMirror(s));
({far:far.depth,near:near.depth,sceneCap:28})
`,context);console.log(JSON.stringify(result));
