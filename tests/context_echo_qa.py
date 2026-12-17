"""Contextual nightmare encounters: position fixtures + actual controls. No campaign-play claim."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
import json
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
errors=[]
with ThreadingHTTPServer(("127.0.0.1",8802),partial(SimpleHTTPRequestHandler,directory=root)) as http:
    Thread(target=http.serve_forever,daemon=True).start()
    with sync_playwright() as pw:
        browser=pw.chromium.launch(args=["--enable-unsafe-swiftshader","--use-gl=angle","--use-angle=swiftshader"])
        p=browser.new_page(viewport={"width":1000,"height":650},reduced_motion="reduce")
        p.on("pageerror",lambda e: errors.append(str(e)))
        p.goto("http://127.0.0.1:8802/")
        p.get_by_role("button",name="Nueva campaña").click()
        p.wait_for_function("mode==='play'")
        p.set_default_timeout(20000)
        def walk(key,condition):
            p.keyboard.down(key)
            try:
                p.wait_for_function(condition,timeout=30000)
            finally:
                p.keyboard.up(key)
        for i in [1,2,5,7]:
            # Fixture only for prerequisite records and approach position. The
            # actual guide, equipment, movement, timed observation and save are used.
            p.evaluate("""i=>{state.beastLog.push(i);if(i===1)state.otherStudies[1]=2;if(i===2)state.cosmic.done.push(3);if(i===5)state.operations.fieldResults[0]=2;if(i===7)state.otherStudies[0]=2}""",i)
            title=p.evaluate("i=>nightmareForm(i).title",i)
            p.get_by_role("button",name="Pausa").click()
            p.get_by_role("button",name="Ecos del bestiario").click()
            p.get_by_role("button",name="Guiar eco: "+title).click()
            p.evaluate("""i=>{let a=nightmareAnchor(i);state.x=a.x;state.z=a.z+18;state.yaw=Math.PI;state.driving=false;state.encounter=null;state.director.active=null;state.director.dread.active=null;state.nightmare.active=null;state.nightmare.cooldown=0;state.flashlight=i===1;state.gear='flashlight'}""",i)
            p.wait_for_function("i=>state.nightmare.active?.i===i",arg=i)
            if i==1:
                assert p.evaluate("nightmareSprites(state).length===0")
                p.keyboard.press("u")
            if i in (2,5):
                p.keyboard.press("i")
                p.get_by_role("button",name="Grabadora" if i==2 else "Detector EMF",exact=True).click()
                p.get_by_role("button",name="Volver a la patrulla").click()
            if i==7:
                walk("ArrowRight","Math.cos(state.yaw-Math.PI)<-.8")
                p.wait_for_function("state.nightmare.active?.phase===1",timeout=12000)
                walk("ArrowLeft","Math.cos(state.yaw-Math.PI)>.99")
            p.wait_for_function("nightmareSprites(state).length>=3")
            p.screenshot(path=f"visual-context-echo-{i}.png")
            p.wait_for_function("i=>state.nightmare.log.includes(i)",arg=i,timeout=20000)
            assert p.evaluate("i=>state.nightmare.log.includes(i)&&state.nightmare.target===-1&&state.score===0",i)
        p.reload()
        p.get_by_role("button",name="Continuar patrulla").click()
        assert p.evaluate("[1,2,5,7].every(i=>state.nightmare.log.includes(i))")
        p.get_by_role("button",name="Pausa").click()
        p.get_by_role("button",name="Ecos del bestiario").click()
        assert p.locator("#card p").inner_text().count("[ARCHIVADO]")==4
        assert not errors,errors
        browser.close()
        Path("qa-context-echo-report.json").write_text(json.dumps({"forms":[1,2,5,7],"method":"prerequisite and approach fixtures; normal guide, tool selection, keyboard turn, timed observation and reload","runtime_errors":errors},ensure_ascii=False,indent=2))
print("PASS four context-linked nightmare forms")
