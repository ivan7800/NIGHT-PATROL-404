/* Logic-only VM test. A stub DOM/canvas does not establish visual/browser correctness. */
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const root=path.resolve(__dirname,'..'),data=fs.readFileSync(path.join(root,'index.html'),'utf8').split('<script>')[1].split('</script>')[0];
const dom=new Map(),storage=new Map();
function obj(){let x=new Proxy(function(){return x},{get(o,p){if(p==='then'||p==='audioContext')return; if(p===Symbol.iterator)return function*(){}; if(p==='getContext')return a=>a==='webgl'?null:x;if(p==='createElement')return obj;if(p==='getElementById')return id=>{if(!dom.has(id))dom.set(id,obj());return dom.get(id)}; if(p in o)return o[p];if(p==='clientWidth')return 960;if(p==='clientHeight')return 540;if(p==='data')return new Uint8Array(64*64*4);return x}});return x}
const context={document:obj(),window:obj(),localStorage:{getItem:k=>storage.get(k)||null,setItem:(k,v)=>storage.set(k,v)},location:{search:'?renderer=canvas',protocol:'file:'},navigator:{},performance,matchMedia:()=>({matches:false}),requestAnimationFrame:()=>{},URLSearchParams,console,Blob,Image:obj(),setTimeout,clearTimeout,assert};
vm.createContext(context);vm.runInContext(data,context);
const result=vm.runInContext(`
sessionKind='campaign';let s=normalizeCampaign(fresh());state=s;
let props=0,rooms=0,checks=0,poses=0;
for(const p of COUNTY_INTERIORS){
 let a=[];personalSetDressing(p,(x,y,z,w,h,d,c,solid,mat)=>a.push({x,y,z,w,h,d,c,solid,mat}));
 assert(a.length>=12&&a.every(v=>!v.solid&&[v.x,v.y,v.z,v.w,v.h,v.d].every(Number.isFinite)&&v.w>0&&v.h>0&&v.d>0&&Math.abs(v.x)+v.w/2<=p.w/2&&Math.abs(v.z)+v.d/2<=p.d/2&&v.y+v.h/2<=p.h));
 props+=a.length;rooms++;
 let home=interiorEvidence(p);assert(!blocked(home.x,home.z,.32));assert(!blocked(p.x,p.z+p.d/2,.32));
}
s.driving=false;s.gear='emf';s.flashlight=false;
for(let i=0;i<8;i++){let p=BESTIARY[i],a=creatureAnchor(p);s.x=a.x;s.z=a.z+14;s.yaw=Math.PI;
 for(let f=0;f<8;f++){s.worldTime=(f+.1)/BEAST_RATES[i];let o=creaturePose(s,i);assert(ART.cells[o.name]&&[o.x,o.z,o.w,o.h,o.y].every(Number.isFinite));poses++}
 assert.equal(beastFrame(i,100,true),beastFrame(i,0,true));
 let r=i===6?55:14,found=false;for(let j=0;j<16;j++){let angle=j*Math.PI/8,x=a.x+Math.sin(angle)*r,z=a.z+Math.cos(angle)*r;if(!blocked(x,z,.32)&&creatureClear({x,z},a)){s.x=x;s.z=z;s.yaw=Math.atan2(a.x-x,a.z-z);found=true;break}}
 s.worldTime=12;assert(found&&creaturePose(s,i).visible);

}
const surfaces=[{x:0,z:-45},{x:105,z:104},{x:COUNTY_BYWAYS[0].points[0][0],z:COUNTY_BYWAYS[0].points[0][1]}];
assert.equal(new Set(surfaces.map(q=>roadCondition(q.x,q.z))).size,3);
for(const q of surfaces)for(const wet of [false,true])for(const dt of [.016,.033,.05]){
 let v=0;
 for(let k=0;k<Math.ceil(8/dt);k++){let n=driveStep(q,v,1,1,false,dt,wet);assert(n.speed>=v&&n.speed<=17&&Number.isFinite(n.yaw));v=n.speed;checks++}
 const initial=v;
 for(let k=0;k<Math.ceil(1/dt);k++){let n=driveStep(q,v,0,0,false,dt,wet);assert(n.speed>=0&&n.speed<=v);v=n.speed;checks++}
 assert(v<initial);
 let rev=driveStep(q,Math.max(1,v),-1,0,false,dt,wet);assert(rev.speed>=0);
 v=initial;for(let k=0;k<Math.ceil(8/dt);k++){let n=driveStep(q,v,0,1,true,dt,wet);assert(n.speed>=0&&n.speed<=v);v=n.speed;checks++}assert.equal(v,0);
 assert(driveStep(q,-4,-1,1,false,dt,wet).yaw<0)
}
let dry=driveStep(surfaces[0],10,0,0,true,.05,false),wet=driveStep(surfaces[0],10,0,0,true,.05,true);assert(dry.speed<wet.speed);
s.director.dread.active={kind:1,x:s.x+12,z:s.z,age:0};let a=s.director.dread.active;
assert.equal(dreadAudioCue(s).gain,0);a.age=4;assert.equal(dreadAudioCue(s).gain,1);a.age=9;assert.equal(dreadAudioCue(s).gain,0);
a.age=4;s.operations.active={kind:0};assert.equal(dreadAudioCue(s),null);s.operations.active=null;
assert.equal(ART.cells?Object.keys(ART.cells).length:0,256);
({props,rooms,checks,poses,atlas:256})
`,context);console.log(JSON.stringify(result));
