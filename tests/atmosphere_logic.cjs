/* Logic-only VM test. A stub DOM/canvas does not establish visual/browser correctness. */
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const root=path.resolve(__dirname,'..'),data=fs.readFileSync(path.join(root,'index.html'),'utf8').split('<script>')[1].split('</script>')[0];
const dom=new Map(),storage=new Map();
function obj(){let x=new Proxy(function(){return x},{get(o,p){if(p==='then'||p==='audioContext')return; if(p===Symbol.iterator)return function*(){}; if(p==='getContext')return a=>a==='webgl'?null:x;if(p==='createElement')return obj;if(p==='getElementById')return id=>{if(!dom.has(id))dom.set(id,obj());return dom.get(id)}; if(p in o)return o[p];if(p==='clientWidth')return 960;if(p==='clientHeight')return 540;if(p==='data')return new Uint8Array(64*64*4);return x}});return x}
const context={document:obj(),window:obj(),localStorage:{getItem:k=>storage.get(k)||null,setItem:(k,v)=>storage.set(k,v)},location:{search:'?renderer=canvas',protocol:'file:'},navigator:{},performance,matchMedia:()=>({matches:false}),requestAnimationFrame:()=>{},URLSearchParams,console,Blob,Image:obj(),setTimeout,clearTimeout,assert};
vm.createContext(context);vm.runInContext(data,context);
const result=vm.runInContext(`
sessionKind='campaign';let s=normalizeCampaign(fresh());state=s;let counts=[],colors=[],density=[],loci=0;
for(let i=0;i<3;i++){
 let g=OTHER_GEOMETRY[i].filter(v=>v.aerial);counts.push(g.length);
 assert(g.length>=15&&g.length<=28);assert(g.every(o=>!o.solid&&o.a[1]-o.a[4]/2>=3.8&&o.a.slice(0,6).every(Number.isFinite)&&o.a.slice(3,6).every(v=>v>0)&&ART.cells[o.a[7]]));
 s.other={room:i,returnAt:{x:0,z:-45,yaw:0}};s.x=0;s.z=10;s.driving=false;
 assert(!otherBlocked(i,0,10,.32)&&!otherBlocked(i,0,32,.32));
 density.push(fogDensity(s));colors.push(fogColor(s).join(','));
 assert(nearbyLamps(s).length<=4&&nearbyLamps(s).length>0);assert(skyBands(650,s).length===5);
}
assert.equal(new Set(colors).size,3);assert.equal(new Set(density).size,3);
s.other=null;
for(const p of FOG_BANKS){
 assert(localFog(p)>=p.d);assert(localFog({x:p.x+p.r*.45,z:p.z})>0);
 const values=[];for(let n=0;n<=100;n++){let q={x:p.x+p.r*n/100,z:p.z};values.push(fogDensity(q));loci++}
 assert(values.every(v=>Number.isFinite(v)&&v>=.012&&v<=.037));
}
for(const p of COUNTY_INTERIORS){let q=interiorEvidence(p);assert.equal(fogDensity(q),.012);assert(!blocked(q.x,q.z,.32))}
assert.equal(Object.keys(ART.cells).length,256);
({counts,realmColors:colors.length,loci,atlas:256})
`,context);console.log(JSON.stringify(result));
