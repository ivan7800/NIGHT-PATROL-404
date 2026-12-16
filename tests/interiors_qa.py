"""Collision paths with a 0.32 pedestrian, plus interaction fixtures (not a playthrough)."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
from threading import Thread
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
# Use actual collision functions at graph vertices and halfway along every edge.
# Grid search is bounded to the local neighborhood, with no reposition inside a path.
paths = """() => {
 const results=[];
 function bfs(label,x,z,radius,targets,isBlocked=blocked,step=.20){
  const half=Math.ceil(radius/step),n=2*half+1,start=half*n+half,seen=new Uint8Array(n*n);
  const queue=[[start,0]],remaining=targets.slice();
  if(isBlocked(x,z,.32))throw Error('Blocked entrance: '+label);
  seen[start]=1;
  for(let head=0;head<queue.length && remaining.length;head++){
   let [id,count]=queue[head],i=id%n,j=Math.floor(id/n),u=x+(i-half)*step,v=z+(j-half)*step;
   for(let k=remaining.length-1;k>=0;k--){
    const [name,tx,tz,range]=remaining[k];
    if(Math.hypot(u-tx,v-tz)<=range){
     results.push({label,name,steps:count,step,x:u,z:v});remaining.splice(k,1);
    }
   }
   for(let [di,dj] of [[1,0],[-1,0],[0,1],[0,-1]]){
    const next=id+di+n*dj;
    if(i+di<0||i+di>=n||j+dj<0||j+dj>=n||seen[next])continue;
    if(isBlocked(u+di*step,v+dj*step,.32)||isBlocked(u+di*step/2,v+dj*step/2,.32))continue;
    seen[next]=1;queue.push([next,count+1]);
   }
  }
  if(remaining.length)throw Error('No path: '+label+JSON.stringify(remaining));
 }
 roomInfo.forEach(({door:[dx,dz],label},i)=>{
  let [x,z,w,d]=buildings[i],{cx,cz}=roomPlans[i];
  const targets=[['mesa',cx,cz,1.3]];
  if(i===1)targets.push(['teléfono',MOTEL_SUITE.x,MOTEL_SUITE.z,.36]);
  bfs(label,x+dx*(w/2+1),z+dz*(d/2+1),Math.max(w,d)+2,targets);
 });
 COUNTY_INTERIORS.forEach((p,i)=>{
  let e=interiorEvidence(p),door=interiorDoor(p);
  bfs(p.name,door.x,door.z+1,p.d+2,[[p.object,e.x,e.z,.18],...(i>=9?[['segundo cuarto',shelterPoint(i-6,1).x,shelterPoint(i-6,1).z,.18]]:[]),...WING_ROOMS.filter(r=>r.building===i).map(r=>[r.name,r.x,r.z,.18])]);
 });
 COUNTY_SITES.forEach(p=>{
  const targets=[0,1].map(k=>{let e=countyClue(p,k);return ['prueba '+k,e.x,e.z,.25]});
  const room=COUNTY_INTERIORS.find(q=>q.site===COUNTY_SITES.indexOf(p));
  if(room){const d=interiorDoor(room);targets.push(['acceso',d.x,d.z+1,.25])}
  bfs(p.name,p.x,p.z+16,27,targets);
 });
 OTHER_ROOMS.forEach((p,i)=>bfs(p.name,0,-30,65,[['estela',0,10,.5],['salida',0,32,.5],...([0,1].map(k=>{let q=otherStudyPoint(i,k);return ['estudio '+k,q.x,q.z,.20]}))],(x,z,r)=>otherBlocked(i,x,z,r),.50));
 return results;
}"""

with ThreadingHTTPServer(("127.0.0.1",8792),partial(SimpleHTTPRequestHandler,directory=root)) as server:
    Thread(target=server.serve_forever,daemon=True).start()
    errors=[]
    with sync_playwright() as pw:
        browser=pw.chromium.launch(args=["--enable-unsafe-swiftshader","--use-gl=angle","--use-angle=swiftshader"])
        p=browser.new_page(viewport={"width":1000,"height":650},reduced_motion="reduce")
        p.on("pageerror",lambda e: (errors.append(str(e)),print(e)))
        p.set_default_timeout(10000)
        p.goto("http://127.0.0.1:8792/")
        p.get_by_role("button",name="Nueva campaña").click()
        p.wait_for_function("mode==='play'")
        routes=p.evaluate(paths)
        assert len(routes)==72, len(routes)
        print("Collision routes",len(routes),flush=True)
        assert p.evaluate("""()=>{let s={x:-10,z:19.5,driving:false,wingLog:[0,0,-1,42]};if(!blocked(s.x,s.z,.32))return false;restoreWings(s);return !blocked(s.x,s.z,.32)&&roomAt(s.x,s.z)===1&&s.wingLog.join()==='0'}""")
        assert p.evaluate("""()=>WING_ROOMS.every(r=>{let p=COUNTY_INTERIORS[r.building],a=[[p.x,p.z+p.d/2+1],[p.x,r.doorZ],[r.x,r.doorZ],[r.x,r.z]];return blocked(r.doorX,p.z-p.d*.3,.32)&&a.slice(1).every(([u,v],i)=>{let [x,z]=a[i],n=Math.ceil(Math.hypot(u-x,v-z)/.1);return Array.from({length:n+1},(_,j)=>!blocked(x+(u-x)*j/n,z+(v-z)*j/n,.32)).every(Boolean)})})""")
        for i in [7,8]:
            p.evaluate("i=>{const r=COUNTY_INTERIORS[i];state.driving=false;state.x=r.x;state.z=r.z+1;state.yaw=Math.PI}",i)
            p.wait_for_timeout(250)
            p.screenshot(path=f"visual-interior-{i}.png")
            p.evaluate("i=>Object.assign(state,interiorEvidence(COUNTY_INTERIORS[i]))",i)
            p.keyboard.press("h")
            p.get_by_role("button",name="Archivar nota interior").click()
        assert "2/3" in p.evaluate("nightCall(state)")
        # Move through the suite doorway with real input from the middle of reception.
        p.evaluate("()=>{state.x=-12;state.z=18;state.yaw=0}")
        p.keyboard.down("w")
        try:
            p.wait_for_function("state.z>=20.2")
        finally:
            p.keyboard.up("w")
        p.evaluate("state.yaw=Math.PI/2")
        p.wait_for_timeout(250)
        p.screenshot(path="visual-interior-motel.png")
        p.keyboard.down("w")
        try:
            p.wait_for_function("inSuite(state)")
        finally:
            p.keyboard.up("w")
        p.keyboard.press("h")
        p.get_by_role("button",name="Archivar hallazgo de sala").click()
        p.reload()
        p.get_by_role("button",name="Continuar patrulla").click()
        assert p.evaluate("inSuite(state)&&state.wingLog.includes(MOTEL_SUITE.id)&&nightCall(state).includes('3/3')")
        p.evaluate("wingJournal()")
        assert "cuarta línea" in p.locator("#card p").inner_text()
        assert not errors,errors
        browser.close()
        (root/"qa-interiors-report.json").write_text(json.dumps({"routes":routes,"errors":errors,"suite_reload":True},ensure_ascii=False,indent=2))
    server.shutdown()
