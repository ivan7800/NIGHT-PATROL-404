([tx,tz,avoidTraffic=false])=>{
 // Read the same collision map as the player. Integer, cardinal walking lanes
 // with spare clearance around a pedestrian. No input or game state changes.
 const sx=Math.round(state.x),sz=Math.round(state.z);
 const gx=Math.round(tx),gz=Math.round(tz);
 const id=(x,z)=>(x+1024)*2048+z+1024;
 const free=(x,z)=>!blocked(x,z,.58)&&(!avoidTraffic||!trafficBlocks(x,z,.68));
 const open=[{x:sx,z:sz,parent:null,cost:0,rank:0}];
 const seen=new Set([id(sx,sz)]);
 let bestD=Infinity,best=null;
 for(let n=0;open.length&&n<25000;n++){
  let a=open.pop(),d=Math.abs(a.x-gx)+Math.abs(a.z-gz);
  if(d<bestD){bestD=d;best=a}
  if(!d)break;
  let next=[];
  for(const [dx,dz] of [[1,0],[-1,0],[0,1],[0,-1]]){
   const x=a.x+dx,z=a.z+dz,k=id(x,z);
   if(seen.has(k)||!free(x,z)||!free(x-dx/2,z-dz/2))continue;
   seen.add(k);
   const length=Math.abs(x-gx)+Math.abs(z-gz);
   const turn=a.parent&&(a.dx!==dx||a.dz!==dz)?1:0;
   next.push({x,z,dx,dz,parent:a,rank:length+turn*.35});
  }
  next.sort((a,b)=>b.rank-a.rank);
  open.push(...next);
 }
 if(bestD>1)throw Error('No walking path from '+[sx,sz]+' to '+[tx,tz]);
 const steps=[];
 for(let a=best;a.parent;a=a.parent){
  if(a===best||a.dx!==a.parent.dx||a.dz!==a.parent.dz){
   if(a===best)steps.push([a.x,a.z]);
   if(a.parent.parent&&(a.dx!==a.parent.dx||a.dz!==a.parent.dz))steps.push([a.parent.x,a.parent.z]);
  }
 }
 return steps.reverse();
}
