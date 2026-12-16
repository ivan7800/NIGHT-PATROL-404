() => {
// Direct tests of the shipped game logic. No movement or UI simulation here.
// Loop over every binary report pattern separately for each act. Threshold
// classes in the second act use the four boundary combinations (3/4, 2/3).
 const counts=Array(8).fill(0);
 function outcome(ending,expected){
  if(ending[0]!==LAST_PRINTS[expected][0])throw Error('Ending mismatch '+ending[0]);
  counts[expected]++;
 }
 if(missions.length!==14||CONSPIRACY.length!==16)throw Error('Night count');
 for(let mask=0;mask<16384;mask++){
  let score=0;
  missions.forEach((m,i)=>{
   if(![0,1].includes(m[7])||!m[5]||!m[6]||m[5]===m[6])throw Error('Case '+i);
   if((mask>>i&1)===m[7])score++;
  });
  for(let signals=0;signals<=14;signals++){
   const ix=score<4?4:score<7?3:score<10?2:score<12||signals<7?1:0;
   outcome(campaignEnding(score,signals),ix);
  }
 }
 for(let mask=0;mask<65536;mask++){
  let n=0;
  const log=Array.from({length:16},(_,i)=>{
   const verified=!!(mask>>i&1);if(verified)n++;
   return {i,verified};
  });
  for(let cases of [3,4])for(let beasts of [2,3]){
   const s={story:{index:16,log,classicScore:7},countyReports:Array(cases),beastLog:Array(beasts)};
   if(!storyValid(s.story)||storyScore(s)!==n)throw Error('Inconsistent score');
   outcome(storyEnding(s),n<9?7:n<14||cases===3||beasts===2?6:5);
  }
 }
 if(!counts.every(n=>n>0))throw Error('Unreachable outcome in rule table');
 let recovered=0,preserved=0;
 for(const p of COUNTY_INTERIORS.slice(7,9)){
  for(const driving of [true,false]){
   const r=driving?1:.32;
   for(const side of [-1,1])for(const axis of ['x','z']){
    const s=fresh();
    s.driving=driving;s.x=p.x;s.z=p.z;
    if(axis==='z')s.x+=2.25; // avoid the open entrance
    s[axis]+=side*((axis==='x'?p.w:p.d)/2+r+.05);
    if(driving){s.cx=s.x;s.cz=s.z}
    if(!blocked(s.x,s.z,r))throw Error('Fixture outside wall');
    const t=parseBackup(backupText(s));
    if(blocked(t.x,t.z,r)||blocked(t.cx,t.cz,1)||dist(s.x,s.z,t.x,t.z)>1||
       t.driving!==driving||(driving&&(t.cx!==t.x||t.cz!==t.z)))throw Error('Legacy wall recovery');
    recovered++;
    const u=parseBackup(backupText(t));
    if(u.x!==t.x||u.z!==t.z||u.cx!==t.cx||u.cz!==t.cz)throw Error('Repeated migration');
    preserved++;
   }
  }
  const parked=fresh();parked.driving=false;parked.cx=p.x;parked.cz=p.z-p.d/2-1.05;
  const fixed=parseBackup(backupText(parked));
  if(blocked(fixed.cx,fixed.cz,1)||fixed.x!==parked.x||fixed.z!==parked.z)throw Error('Parked patrol migration');
  recovered++;
 }
 for(const source of [
  {...fresh(),x:Infinity},{...fresh(),x:WORLD_LIMIT+1},{...fresh(),n:1,log:[null]},
  {...fresh(),other:{room:1,returnAt:null}},{...fresh(),extra:'x'.repeat(MAX_BACKUP)}]){
  let rejected=false;
  try {parseBackup(backupText(source))}catch{rejected=true}
  if(!rejected)throw Error('Invalid save accepted');
 }
 return {counts,combinations:counts.reduce((a,b)=>a+b),recovered,preserved,invalid:5};
}
