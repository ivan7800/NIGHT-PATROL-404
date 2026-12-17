"""Normal opening timing, then position fixtures and actual controls for the Dread update."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
import json
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
errors=[]
with ThreadingHTTPServer(("127.0.0.1",8805),partial(SimpleHTTPRequestHandler,directory=root)) as http:
    Thread(target=http.serve_forever,daemon=True).start()
    with sync_playwright() as pw:
        browser=pw.chromium.launch(args=["--enable-unsafe-swiftshader","--use-gl=angle","--use-angle=swiftshader"])
        p=browser.new_page(viewport={"width":1280,"height":720},reduced_motion="reduce")
        p.on("pageerror",lambda e:errors.append(str(e)))
        p.goto("http://127.0.0.1:8805/")
        p.get_by_role("button",name="Nueva campaña").click()
        p.wait_for_function("mode==='play'")
        p.evaluate("setQuality('low')")
        # No position, campaign or clock injection during the opening.
        p.keyboard.down("w")
        p.wait_for_timeout(1200)
        p.keyboard.up("w")
        p.keyboard.down(" ")
        p.wait_for_function("speed===0")
        p.keyboard.up(" ")
        p.wait_for_function("state.director.dread.omens.active?.kind===0",timeout=90000)
        opening=p.evaluate("state.worldTime")
        assert opening>=13 and opening<=120,opening
        p.wait_for_function("document.getElementById('soundCaption').textContent.includes('última llamada')")
        p.wait_for_function("mix && audio.state==='running' && mix.radioInterference.gain.gain.value>.005")
        p.screenshot(path="visual-dread61-opening.png")
        p.wait_for_function("!state.director.dread.omens.active",timeout=30000)
        p.reload()
        p.get_by_role("button",name="Continuar patrulla").click()
        assert p.evaluate("state.director.dread.omens.history[0].kind===0 && !state.director.dread.omens.active")
        # From here, explicit fixtures isolate presentation/response. Gameplay clock remains live.
        p.evaluate("""()=>{state.x=state.cx=0;state.z=state.cz=-240;state.yaw=state.cyaw=0;state.driving=false;state.flashlight=false;state.gear='flashlight';
         state.encounter=null;state.encounterIssued=true;state.director.dread.active=null;state.director.dread.wait=180;state.nightmare.active=null;state.nightmare.cooldown=180;
         let o=state.director.dread.omens,p=omenPlacement(state,1);if(!p)throw Error('No safe fixture');
         o.active={...p,kind:1,age:1,look:0};o.wait=50}""")
        p.wait_for_timeout(250)
        assert p.evaluate("omenSprites(state).length===1")
        p.screenshot(path="visual-dread61-peripheral.png")
        p.evaluate("()=>{let a=state.director.dread.omens.active;state.yaw=Math.atan2(a.x-state.x,a.z-state.z)}")
        p.keyboard.press("u")
        p.wait_for_function("state.flashlight&&!state.director.dread.omens.active",timeout=12000)
        p.evaluate("""()=>{state.driving=true;state.yaw=state.cyaw=0;state.x=state.cx=0;state.z=state.cz=-240;speed=0;
         state.director.dread.omens.active={kind:2,x:0,z:-260,yaw:0,side:1,age:1,look:0}}""")
        p.wait_for_function("rearTraffic(state).some(v=>v.phantom)")
        p.wait_for_timeout(250)
        p.screenshot(path="visual-dread61-mirror.png")
        p.evaluate("state.yaw=Math.PI")
        p.wait_for_function("!state.director.dread.omens.active&&!rearTraffic(state).some(v=>v.phantom)")
        p.evaluate("""()=>{let q=COUNTY_INTERIORS[0];state.x=q.x;state.z=q.z;state.driving=false;
         state.director.dread.omens.active={kind:3,x:q.x+3,z:q.z,yaw:0,side:1,age:1,look:0}}""")
        p.wait_for_function("document.getElementById('soundCaption').textContent.includes('Tres golpes')")
        p.screenshot(path="visual-dread61-station.png")
        p.evaluate("""()=>{state.x=0;state.z=-240;state.yaw=0;state.driving=false;let p=omenPlacement(state,4);if(!p)throw Error('No safe fixture');
         state.director.dread.omens.active={...p,kind:4,age:1,look:0}}""")
        p.wait_for_function("omenSprites(state).length===2")
        p.wait_for_timeout(250)
        p.screenshot(path="visual-dread61-signs.png")
        p.evaluate("startOperation(state,0)")
        p.wait_for_function("!state.director.dread.omens.active")
        assert not errors,errors
        browser.close()
        Path("qa-dread61-report.json").write_text(json.dumps({"opening_world_seconds":opening,"visual_fixtures":4,"opening_without_position_or_clock_injection":True,"runtime_errors":errors,"method":"actual controls and normal opening timer; later position and effect fixtures, not a human fear evaluation"},ensure_ascii=False,indent=2))
