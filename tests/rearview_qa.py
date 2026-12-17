"""Browser-rendered rear view checks with explicit position/omen fixtures."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
import json, os
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
results = []
errors = []
with ThreadingHTTPServer(("127.0.0.1", 8806), partial(SimpleHTTPRequestHandler, directory=root)) as http:
    Thread(target=http.serve_forever, daemon=True).start()
    with sync_playwright() as pw:
        launch = dict(args=["--enable-unsafe-swiftshader", "--use-gl=angle", "--use-angle=swiftshader"])
        if os.getenv("NP404_CHROMIUM_PATH"):
            launch["executable_path"] = os.environ["NP404_CHROMIUM_PATH"]
        browser = pw.chromium.launch(**launch)
        for width, height, touch in [(1280,720,False),(900,600,False),(390,844,True),(844,390,True)]:
            p = browser.new_page(viewport={"width":width,"height":height}, has_touch=touch, is_mobile=touch, reduced_motion="reduce")
            p.on("pageerror", lambda e: errors.append(str(e)))
            p.goto("http://127.0.0.1:8806/?renderer=canvas")
            p.get_by_role("button", name="Nueva campaña").click()
            p.wait_for_function("mode==='play'")
            p.evaluate("""()=>{setQuality('low');state.x=state.cx=0;state.z=state.cz=-240;state.yaw=state.cyaw=0;state.driving=true;speed=0;
             state.encounter=null;state.encounterIssued=true;state.director.dread.active=null;state.director.dread.wait=180;
             state.nightmare.active=null;state.nightmare.cooldown=180;
             state.director.dread.omens.active=null;state.director.dread.omens.wait=180}""")
            mirror=p.locator("#rearView")
            mirror.wait_for(state="visible")
            count="""()=>{let c=document.getElementById('rearView'),d=c.getContext('2d').getImageData(0,0,c.width,c.height).data,n=0;for(let i=0;i<d.length;i+=4)if(d[i]===246&&d[i+1]===232&&d[i+2]===194)n++;return n}"""
            assert p.evaluate(count)==0
            p.screenshot(path=f"visual-rearview-{width}-normal.png")
            p.evaluate("state.director.dread.omens.active={kind:2,x:0,z:-260,yaw:0,side:1,age:1,look:0}")
            p.wait_for_function(count)
            far=p.evaluate(count)
            p.evaluate("state.director.dread.omens.active.age=9")
            p.wait_for_function(f"({count})() > {far}*2")
            near=p.evaluate(count)
            box=mirror.bounding_box()
            assert box and box["width"]>=100 and box["x"]>=0 and box["x"]+box["width"]<=width+1,box
            top=p.locator("#top .panel").bounding_box()
            m=p.locator("#map").bounding_box()
            def overlap(a,b):
                return a["x"]<b["x"]+b["width"] and a["x"]+a["width"]>b["x"] and a["y"]<b["y"]+b["height"] and a["y"]+a["height"]>b["y"]
            assert not overlap(box,top) and not overlap(box,m),(box,top,m)
            p.screenshot(path=f"visual-rearview-{width}-near.png")
            p.evaluate("state.yaw=Math.PI")
            p.wait_for_function(f"!state.director.dread.omens.active && ({count})()===0")
            p.evaluate("state.driving=false")
            mirror.wait_for(state="hidden")
            results.append(dict(width=width,height=height,touch=touch,far_pixels=far,near_pixels=near,mirror=box))
            p.close()
        browser.close()
assert not errors,errors
Path("qa-rearview-report.json").write_text(json.dumps({"fixtures":results,"page_errors":errors},indent=2))
print(json.dumps(results))
