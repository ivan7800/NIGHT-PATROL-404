"""Visual fixtures for atmosphere and renderer parity. Not a physical performance test."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
import json
from playwright.sync_api import sync_playwright

root=Path(__file__).resolve().parents[1]
report={}
with ThreadingHTTPServer(("127.0.0.1",8803),partial(SimpleHTTPRequestHandler,directory=root)) as http:
    Thread(target=http.serve_forever,daemon=True).start()
    with sync_playwright() as pw:
        browser=pw.chromium.launch(args=["--enable-unsafe-swiftshader","--use-gl=angle","--use-angle=swiftshader"])
        for label,query in [("webgl",""),("canvas","?renderer=canvas")]:
            p=browser.new_page(viewport={"width":1000,"height":650},reduced_motion="reduce")
            errors=[]
            p.on("pageerror",lambda e: errors.append(str(e)))
            p.goto("http://127.0.0.1:8803/"+query)
            p.get_by_role("button",name="Nueva campaña").click()
            p.wait_for_function("mode==='play'")
            renderer=p.locator("body").get_attribute("data-renderer")
            assert renderer==("webgl" if label=="webgl" else "canvas3d"),renderer
            for i in range(3):
                p.evaluate("""i=>{state.other={room:i,returnAt:{x:0,z:-45,yaw:0}};state.driving=false;state.x=0;state.z=-30;state.yaw=0;state.worldTime=0}""",i)
                p.wait_for_timeout(300)
                p.screenshot(path=f"visual-atmos-{label}-realm-{i}.png")
                assert p.evaluate("!otherBlocked(state.other.room,state.x,state.z,.32)&&nearbyLamps(state).length<=4")
                p.evaluate("""i=>{state.x=OTHER_STUDIES[i].x;state.z=-7;state.yaw=Math.PI}""",i)
                p.wait_for_timeout(250)
                p.screenshot(path=f"visual-atmos-{label}-chamber-{i}.png")
            for i in [3,5,9,10]:
                p.evaluate("""i=>{state.other=null;let p=COUNTY_INTERIORS[i],d=interiorDoor(p);state.driving=false;state.x=d.x;state.z=d.z+16;state.yaw=Math.PI;state.worldTime=0}""",i)
                p.wait_for_timeout(250)
                p.screenshot(path=f"visual-atmos-{label}-facade-{i}.png")
            assert not errors,errors
            report[label]={"renderer":renderer,"views":10,"runtime_errors":errors,"method":"position fixtures, real rendered screenshots; software Chromium"}
            p.close()
        browser.close()
    Path("qa-atmosphere-report.json").write_text(json.dumps(report,indent=2))
