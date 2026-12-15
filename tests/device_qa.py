"""Device emulation, fallback, malformed saves and measured frame pacing.
Not a physical-device certification. Output is evidence, not an estimated FPS."""
from pathlib import Path
import subprocess, sys, time, urllib.request, json, statistics
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
server=subprocess.Popen([sys.executable,"-m","http.server","8766","--bind","127.0.0.1"],cwd=root)
url="http://127.0.0.1:8766/"
report={"environment":"CI Chromium, software GPU; mobile/gamepad emulated", "results":{}, "timing":{}}
def mark(name):
    report["results"][name]="PASS"
    print("PASS:",name)
def sample(p,profile):
    p.evaluate("q=>setQuality(q)",profile)
    p.wait_for_function("canvas.height===QUALITY[quality]")
    values=p.evaluate("""()=>new Promise(resolve=>{let a=[],start=performance.now(),prev=start;function f(t){a.push(t-prev);prev=t;if(t-start>=2000||a.length>=180)resolve(a.slice(1));else requestAnimationFrame(f)}requestAnimationFrame(f)})""")
    assert len(values)>=5
    ordered=sorted(values)
    report["timing"][profile]={"samples":len(values),"median_ms":round(statistics.median(values),2),"p95_ms":round(ordered[min(len(ordered)-1,int(len(ordered)*.95))],2)}
    print("FRAME TIMING",profile,report["timing"][profile])
try:
    for _ in range(60):
        try:
            urllib.request.urlopen(url,timeout=1).close()
            break
        except Exception:
            time.sleep(.2)
    else:
        raise RuntimeError("HTTP startup failed")
    with sync_playwright() as pw:
        browser=pw.chromium.launch(headless=True,args=["--enable-unsafe-swiftshader","--use-gl=angle","--use-angle=swiftshader"])
        p=browser.new_page(viewport={"width":1000,"height":650},reduced_motion="reduce")
        errors=[]
        p.on("pageerror",lambda e: errors.append(str(e)))
        p.goto(url)
        p.get_by_role("button",name="Nueva campaña").click()
        p.wait_for_function("mode==='play'")
        p.evaluate("""()=>{window.fakePad={axes:[0,0,0,0],buttons:Array.from({length:16},()=>({pressed:false,value:0}))};Object.defineProperty(navigator,'getGamepads',{configurable:true,value:()=>[window.fakePad]})}""")
        p.evaluate("fakePad.axes[1]=-1")
        p.wait_for_function("state.z>-43",timeout=20000)
        p.evaluate("fakePad.axes[1]=0;fakePad.buttons[1].pressed=true")
        p.wait_for_function("Math.abs(speed)<.3",timeout=15000)
        p.evaluate("fakePad.buttons[1].pressed=false;fakePad.buttons[0].pressed=true")
        p.wait_for_function("!state.driving")
        p.evaluate("fakePad.buttons[0].pressed=false")
        p.wait_for_timeout(180)
        p.evaluate("fakePad.buttons[9].pressed=true")
        p.wait_for_function("mode==='menu'")
        mark("simulated gamepad accelerate/brake/exit/pause")
        p.evaluate("fakePad.buttons[9].pressed=false")
        p.wait_for_timeout(120)
        p.evaluate("fakePad.buttons[13].pressed=true")
        p.wait_for_function("document.activeElement && document.activeElement.textContent==='Volver a la patrulla'")
        p.evaluate("fakePad.buttons[13].pressed=false")
        p.wait_for_timeout(120)
        p.evaluate("fakePad.buttons[13].pressed=true")
        p.wait_for_function("document.activeElement && document.activeElement.textContent==='Opciones gráficas'")
        p.evaluate("fakePad.buttons[13].pressed=false")
        p.wait_for_timeout(120)
        p.evaluate("fakePad.buttons[0].pressed=true")
        p.wait_for_function("document.getElementById('dialogTitle').textContent==='Calidad gráfica'")
        p.evaluate("fakePad.buttons[0].pressed=false")
        p.get_by_role("button",name="Volver",exact=True).click()
        p.locator("#pause").click()
        mark("simulated gamepad menu navigation and confirmation")
        p.get_by_role("button",name="Volver a la patrulla").click()
        p.evaluate("fakePad.buttons[9].pressed=false")
        for profile in ["low","balanced","high"]:
            sample(p,profile)
        assert not errors,errors
        p.locator("#pause").click()
        p.get_by_role("button",name="Menú principal").click()
        p.evaluate("""()=>localStorage.setItem(SAVE,JSON.stringify({...fresh(1),score:1,log:[null]}))""")
        p.reload()
        assert p.get_by_role("button",name="Continuar patrulla").count()==0
        p.get_by_role("button",name="Nueva campaña").click()
        assert p.evaluate("state.n===0 && state.log.length===0")
        mark("malformed save rejected and new campaign starts")
        p.close()
        # Real Canvas fallback path, not a screenshot-only test.
        p=browser.new_page(viewport={"width":900,"height":600},reduced_motion="reduce")
        p.goto(url+"?renderer=canvas")
        p.get_by_role("button",name="Nueva campaña").click()
        p.wait_for_function("document.body.dataset.renderer==='canvas3d'")
        p.keyboard.down("w")
        p.wait_for_function("state.z>-43",timeout=25000)
        p.keyboard.up("w")
        p.screenshot(path="visual-qa-canvas.png")
        mark("Canvas fallback start and actual movement")
        p.close()
        for label,width,height in [("portrait",390,844),("landscape",844,390)]:
            ctx=browser.new_context(viewport={"width":width,"height":height},is_mobile=True,has_touch=True,device_scale_factor=2,reduced_motion="reduce")
            p=ctx.new_page()
            p.goto(url)
            p.get_by_role("button",name="Nueva campaña").tap()
            p.wait_for_function("!document.getElementById('touch').hidden")
            assert p.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
            # All control centres within the viewport and hit-testable.
            assert p.evaluate("""()=>[...document.querySelectorAll('#touch button,#tools button')].every(b=>{let r=b.getBoundingClientRect(),x=r.x+r.width/2,y=r.y+r.height/2;return x>=0&&x<innerWidth&&y>=0&&y<innerHeight&&b.contains(document.elementFromPoint(x,y))})"""),label
            button=p.locator('#touch [data-key="w"]')
            box=button.bounding_box()
            cdp=ctx.new_cdp_session(p)
            x=box["x"]+box["width"]/2;y=box["y"]+box["height"]/2
            cdp.send("Input.dispatchTouchEvent",{"type":"touchStart","touchPoints":[{"x":x,"y":y}]})
            try:
                p.wait_for_function("state.z>-43",timeout=25000)
            finally:
                cdp.send("Input.dispatchTouchEvent",{"type":"touchEnd","touchPoints":[]})
            p.wait_for_function("!keys.has('w')")
            # Compact HUD must not cover the center; detail and map are real touch controls.
            assert p.locator("#hudDetails").is_hidden()
            assert p.evaluate("document.querySelector('#top .panel').getBoundingClientRect().bottom < innerHeight*.50"),label
            p.locator("#hudDetailToggle").tap()
            assert p.locator("#hudDetails").is_visible()
            assert p.locator("#hudDetailToggle").get_attribute("aria-expanded")=="true"
            p.locator("#hudDetailToggle").tap()
            assert p.locator("#hudDetails").is_hidden()
            p.locator("#map").tap()
            assert p.evaluate("countyMap===true")
            p.locator("#map").tap()
            assert p.evaluate("countyMap===false")
            p.screenshot(path=f"visual-qa-mobile-{label}.png")
            mark("emulated mobile "+label+" controls and movement")
            ctx.close()
        browser.close()
    report["overall"]="PASS"
finally:
    (root/"qa-device-report.json").write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding="utf-8")
    server.terminate()
