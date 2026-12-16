/* Logic-only VM test. A stub DOM/canvas does not establish visual/browser correctness. */
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const root=path.resolve(__dirname,'..'),data=fs.readFileSync(path.join(root,'index.html'),'utf8').split('<script>')[1].split('</script>')[0];
const dom=new Map(),storage=new Map();
function obj(){let x=new Proxy(function(){return x},{get(o,p){if(p==='then'||p==='audioContext')return; if(p===Symbol.iterator)return function*(){}; if(p==='getContext')return a=>a==='webgl'?null:x;if(p==='createElement')return obj;if(p==='getElementById')return id=>{if(!dom.has(id))dom.set(id,obj());return dom.get(id)}; if(p in o)return o[p];if(p==='clientWidth')return 960;if(p==='clientHeight')return 540;if(p==='data')return new Uint8Array(64*64*4);return x}});return x}
const context={document:obj(),window:obj(),localStorage:{getItem:k=>storage.get(k)||null,setItem:(k,v)=>storage.set(k,v)},location:{search:'?renderer=canvas',protocol:'file:'},navigator:{},performance,matchMedia:()=>({matches:false}),requestAnimationFrame:()=>{},URLSearchParams,console,Blob,Image:obj(),setTimeout,clearTimeout,assert};
vm.createContext(context);vm.runInContext(data,context);
const result=vm.runInContext(`
sessionKind='campaign';let outcomes=0,stops=0,expired=0,legacy=0;
for(const kind of [4,5])for(const verified of [false,true]){
 state=normalizeCampaign(fresh());let s=state,f=FIELD_OPERATIONS[kind];assert(startOperation(s,kind));
 const go=()=>{let p=operationGoal(s);assert(p);assert(!blocked(p.x,p.z,.32));Object.assign(s,p);s.driving=false;stops++};
 go();if(kind===4){assert(recordOperationClue(s));go();s.gear='flashlight'}else{s.driving=false}
 let a=s.operations.active,heading=Math.atan2(f.focus.x-s.x,f.focus.z-s.z);s.yaw=heading;
 for(let i=0;i<130;i++)advanceOperation(s,.05,0,0);assert.equal(a.progress,0);
 if(kind===4)s.gear='camera';else {s.driving=true;assert(!blocked(s.x,s.z,1))}
 s.yaw=heading+Math.PI;advanceOperation(s,.05,0,0);assert.equal(a.progress,0);
 s.yaw=heading;advanceOperation(s,.05,0,0);assert(a.progress>0);advanceOperation(s,.05,.1,1);assert.equal(a.progress,0);
 advanceOperation(s,.05,0,0);assert(a.progress>0);let t=parseBackup(backupText(s));assert.equal(t.operations.active.progress,0);assert.equal(t.operations.active.stage,a.stage);
 for(let i=0;i<125;i++){advanceOperation(s,.05,0,0);if(a.stage===(kind===4?2:1))break}
 assert.equal(a.stage,kind===4?2:1);go();if(kind===5){assert(recordOperationClue(s));go()}
 assert(!recordOperationClue(s));assert(!fieldOperationClose(s,8));
 assert(fieldOperationClose(s,verified?f.correct:1-f.correct));assert.equal(s.operations.history.at(-1).verified,verified);assert.equal(s.operations.fieldResults[kind-4],verified?2:1);assert.equal(s.score,0);
 t=parseBackup(backupText(s));assert.equal(t.operations.fieldResults[kind-4],verified?2:1);
 assert.equal(fieldOperationConnections(t).length,verified?1:0);
 if(verified){s.cosmic.done.push(kind===4?4:3);assert(fieldOperationConnections(s)[0].includes(kind===4?'caja':'frecuencia'));assert(startOperation(s,kind));finishOperation(s,false);assert.equal(s.operations.fieldResults[kind-4],2)}
 resolve(missions[0][7]);assert.equal(state.operations.fieldResults[kind-4],verified?2:1);outcomes++;
}
for(const kind of [4,5]){
 let s=normalizeCampaign(fresh());startOperation(s,kind);s.operations.active.remaining=.01;
 assert.equal(advanceOperation(s,.02,0,0),'expired');assert.equal(s.operations.fieldResults[kind-4],1);expired++;
 s.operations={history:[{kind,verified:true},{kind,verified:false}],active:{kind,stage:99,progress:0,remaining:100}};restoreOperations(s);assert.equal(s.operations.active,null);assert.equal(s.operations.fieldResults[kind-4],2);legacy++;
}
({outcomes,stops,expired,legacy})
`,context);console.log(JSON.stringify(result));
