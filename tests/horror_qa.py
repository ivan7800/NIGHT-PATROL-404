"""Directed horror, authored creatures and migration in the real browser engine.
Uses position fixtures plus keyboard movement. No campaign or device claims.
"""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
errors = []
with ThreadingHTTPServer(("127.0.0.1", 8793), partial(SimpleHTTPRequestHandler, directory=root)) as http:
    Thread(target=http.serve_forever, daemon=True).start()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch(args=["--enable-unsafe-swiftshader", "--use-gl=angle", "--use-angle=swiftshader"])
            p = browser.new_page(viewport={"width": 1000, "height": 650}, reduced_motion="no-preference")
            p.on("pageerror", lambda e: errors.append(str(e)))
            p.goto("http://127.0.0.1:8793/")
            p.get_by_role("button", name="Nueva campaña").click()
            p.wait_for_function("mode==='play'")
            # Pairwise cases over all nine districts and all thirty nights.
            result = p.evaluate("""()=>{
             const seen=new Set(),s=normalizeCampaign(fresh());
             let count=0;
             for(const zone of DISTRICTS)for(let night=1;night<=30;night++){
              s.x=zone.x;s.z=zone.z;s.n=Math.min(night-1,13);s.story=night<=14?null:{index:night-15,log:[]};
              for(const sanity of [40,100]){
               s.sanity=sanity;
               const c=dreadContext(s);
               if(c.zone!==DISTRICTS.indexOf(zone)||c.night!==night||c.rest<60||c.rest>136)throw Error('context');
               seen.add(c.kind);count++;
              }
             }
             return [count,seen.size]
            }""")
            assert result == [540, 4], result
            assert p.evaluate("""()=>{
             const s=normalizeCampaign(fresh()),d=s.director.dread;
             s.x=0;s.z=-240;s.yaw=0;
             const rest=dreadContext(s).rest;
             s.log=[{verified:false}];if(dreadContext(s).rest>=rest)return false;
             s.sanity=32;if(dreadContext(s).rest<=rest)return false;s.sanity=100;
             for(let i=0;i<12;i++){
              d.wait=0;let previous=d.trail.slice(-2);
              if(advanceDread(s,.1,.4)!=='start'||previous.some(e=>e.kind===d.active.kind))return false;
              if(!dreadSprites(s).length||advanceDread(s,.5,0)!=='seen')return false;
              for(let j=0;j<9;j++)advanceDread(s,1,0);
              if(d.active||d.wait<50||advanceDread(s,1,.6))return false;
             }
             if(d.trail.length!==8||s.score!==0||s.sanity!==100)return false;
             for(const busy of [{operations:{active:{}}},{cosmic:{active:{}}},{encounter:{}},{nightmare:{active:{}}},{loopActive:true},{sanity:25},{x:52,z:-30}]){
              d.wait=0;if(advanceDread({...s,...busy},.1,.4)||d.active)return false
             }
             d.wait=0;if(advanceDread(s,.1,.4)!=='start')return false;
             s.director.active={accepted:true};return advanceDread(s,.1,.4)==='end'&&!d.active&&!dreadSprites(s).length
            }""")
            assert p.evaluate("""()=>{
             let s=normalizeCampaign(fresh());
             s.director.dread={trail:[null,{kind:9,zone:2,night:1}],wait:-10,active:{x:1,z:2,age:NaN}};
             restoreDirector(s);
             return !s.director.dread.active&&!s.director.dread.trail.length&&s.director.dread.wait===0
            }""")
            assert p.evaluate("""()=>{
             const s=normalizeCampaign(fresh()),ctx=ART.atlas.getContext('2d');
             s.driving=false;s.gear='emf';s.yaw=Math.PI;
             for(let i=0;i<8;i++){
              const a=creatureAnchor(BESTIARY[i]);s.x=a.x;s.z=a.z+14;
              const pose=creaturePose(s,i);
              if(!pose.visible||!ART.cells[pose.name]||blocked(pose.x,pose.z,.32))throw Error('pose '+i);
              if(i===5)s.gear='flashlight';s.flashlight=true;s.beastNoise=1;s.binocular=true;s.beastMotion[i]=5;
              const reacted=creaturePose(s,i);
              if(JSON.stringify(reacted)===JSON.stringify(pose))throw Error('response '+i);
              s.gear='emf';s.flashlight=false;s.beastNoise=0;s.binocular=false;
             }
             for(const {i} of NIGHTMARE_FORMS){
              const a=creatureAnchor(BESTIARY[i]);s.x=a.x;s.z=a.z+18;
              s.nightmare.active={...a,i,elapsed:0};
              const first=nightmareSprites(s)[0].name;s.nightmare.active.elapsed=1;
              const second=nightmareSprites(s)[0].name;
              if(first===second)return false;
              const pixels=n=>{let [x,y]=ART.cells[n];return ctx.getImageData(x*64,y*64,64,64).data};
              const raw=pixels(first),echo=pixels(second);
              if(!echo.some((v,j)=>j%4===3&&v)||!echo.some((v,j)=>v!==raw[j]))return false
             }
             return true
            }""")
            # Move with actual input after placing the patrol on a straight road.
            p.evaluate("""()=>{state.x=state.cx=0;state.z=state.cz=-240;state.yaw=state.cyaw=0;
             state.director.dread.wait=0;state.driving=true;speed=0}""")
            p.keyboard.down("w")
            try:
                p.wait_for_function("!!state.director.dread.active", timeout=8000)
            finally:
                p.keyboard.up("w")
            p.wait_for_function("state.director.dread.trail.length===1", timeout=8000)
            p.screenshot(path=str(root / "visual-dread-road.png"))
            p.reload()
            p.get_by_role("button", name="Continuar patrulla").click()
            assert p.evaluate("state.director.dread.trail.length===1&&dreadArchive(state).includes('Noche 1')")
            assert not errors, errors
            print("VERIFICADO", result, "contexts, scenes, pacing, exclusions, 8 responses, 4 poses, keyboard and reload")
            browser.close()
    finally:
        http.shutdown()
