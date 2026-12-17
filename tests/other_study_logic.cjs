/* Logic-only VM test. A stub DOM/canvas does not establish visual/browser correctness. */
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const root=path.resolve(__dirname,'..'),data=fs.readFileSync(path.join(root,'index.html'),'utf8').split('<script>')[1].split('</script>')[0];
const dom=new Map(),storage=new Map();
function obj(){let x=new Proxy(function(){return x},{get(o,p){if(p==='then'||p==='audioContext')return; if(p===Symbol.iterator)return function*(){}; if(p==='getContext')return a=>a==='webgl'?null:x;if(p==='createElement')return obj;if(p==='getElementById')return id=>{if(!dom.has(id))dom.set(id,obj());return dom.get(id)}; if(p in o)return o[p];if(p==='clientWidth')return 960;if(p==='clientHeight')return 540;if(p==='data')return new Uint8Array(64*64*4);return x}});return x}
const context={document:obj(),window:obj(),localStorage:{getItem:k=>storage.get(k)||null,setItem:(k,v)=>storage.set(k,v)},location:{search:'?renderer=canvas',protocol:'file:'},navigator:{},performance,matchMedia:()=>({matches:false}),requestAnimationFrame:()=>{},URLSearchParams,console,Blob,Image:obj(),setTimeout,clearTimeout,assert};
vm.createContext(context);vm.runInContext(data,context);
const result=vm.runInContext(`
sessionKind='campaign';let samples=0,studies=0,migrations=0;
let s=normalizeCampaign(fresh());state=s;
let captures;dialog=(title,body,buttons)=>{mode='menu';captures=buttons};
for(let i=0;i<3;i++){
 const p=OTHER_STUDIES[i],a=otherStudyPoint(i,0),b=otherStudyPoint(i,1),g=OTHER_GATES[i];
 s.other={room:i,returnAt:{x:g.x,z:g.z,yaw:0}};s.driving=false;
 for(let x=0;x*Math.sign(p.x)<=Math.abs(p.x);x+=Math.sign(p.x)*.1){assert(!otherBlocked(i,x,a.z,.32));samples++}
 for(let z=a.z;z>=b.z;z-=.1){assert(!otherBlocked(i,p.x,z,.32));samples++}
 Object.assign(s,a);assert(otherStudyInspect());captures[0][1]();assert.equal(s.otherStudies[i],1);
 Object.assign(s,b);s.gear='flashlight';s.yaw=Math.PI;assert(otherStudyInspect());assert.equal(otherStudyRecording,null);
 s.gear=p.gear;s.yaw=0;assert(otherStudyInspect());assert.equal(otherStudyRecording,null);
 s.yaw=Math.PI;assert(otherStudyInspect());assert(otherStudyRecording);otherStudyAdvance(s,.05,.05);assert.equal(otherStudyRecording,null);
 assert(otherStudyInspect());for(let j=0;j<62;j++)otherStudyAdvance(s,.05,0);
 assert.equal(s.otherStudies[i],2);assert.equal(s.score,0);let t=parseBackup(backupText(s));assert.equal(t.otherStudies[i],2);assert.equal(t.other.room,i);studies++;
 let old=normalizeCampaign(fresh());old.driving=false;old.other={room:i,returnAt:{x:g.x,z:g.z,yaw:0}};old.x=p.x+5;old.z=-14;assert(otherBlocked(i,old.x,old.z,.32));
 let repaired=parseBackup(backupText(old));assert(otherActive(repaired));assert(!otherBlocked(i,repaired.x,repaired.z,.32));let u=parseBackup(backupText(repaired));assert.equal(u.x,repaired.x);assert.equal(u.z,repaired.z);migrations++;
}
assert.equal(otherStudyCount(s),3);assert(otherStudyEpilogue(s).includes(OTHER_STUDIES[2].name));s.other=null;resolve(missions[0][7]);assert.equal(otherStudyCount(state),3);assert.equal(state.n,1);
({samples,studies,migrations,nightPersistence:true})
`,context);console.log(JSON.stringify(result));
