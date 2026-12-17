"""Other Side studies: position fixtures + actual controls. No campaign-play claim."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
import json
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
errors=[]
with ThreadingHTTPServer(("127.0.0.1",8800),partial(SimpleHTTPRequestHandler,directory=root)) as http:
    Thread(target=http.serve_forever,daemon=True).start()
    with sync_playwright() as pw:
        browser=pw.chromium.launch(args=["--enable-unsafe-swiftshader","--use-gl=angle","--use-angle=swiftshader"])
        p=browser.new_page(viewport={"width":1000,"height":650},reduced_motion="reduce")
        p.on("pageerror",lambda e: errors.append(str(e)))
        p.goto("http://127.0.0.1:8800/")
        p.get_by_role("button",name="Nueva campaña").click()
        p.wait_for_function("mode==='play'")
        p.set_default_timeout(20000)
        def walk(key,condition):
            p.keyboard.down(key)
            try:
                p.wait_for_function(condition,timeout=30000)
            finally:
                p.keyboard.up(key)
        for i,gear in enumerate(("Cámara","Grabadora","Detector EMF")):
            # Spawn at an actual surface gate; cross it with H and the normal dialog.
            p.evaluate("""i=>{let g=OTHER_GATES[i];state.x=g.x;state.z=g.z;state.yaw=0;state.driving=false;state.other=null}""",i)
            p.keyboard.press("h")
            p.get_by_role("button",name="Cruzar el umbral").click()
            assert p.evaluate("i=>otherActive(state)&&state.other.room===i",i)
            # Keyboard traversal along the central avenue and into the side chamber.
            walk("w","state.z>=-7.15")
            p.evaluate("i=>state.yaw=Math.sign(OTHER_STUDIES[i].x)*Math.PI/2",i)
            walk("w",f"Math.abs(state.x-OTHER_STUDIES[{i}].x)<.35")
            p.evaluate("state.yaw=Math.PI")
            p.screenshot(path=f"visual-other-study-{i}.png")
            p.keyboard.press("h")
            p.get_by_role("button",name="Archivar primera observación").click()
            walk("w","state.z<=-14.8")
            p.keyboard.press("i")
            p.get_by_role("button",name=gear,exact=True).click()
            p.get_by_role("button",name="Volver a la patrulla").click()
            p.keyboard.press("h")
            p.wait_for_function("otherStudyRecording!==null")
            p.wait_for_function(f"state.otherStudies[{i}]===2",timeout=30000)
            p.get_by_role("button",name="Pausa").click()
            p.get_by_role("button",name="Regresar a Blackwood").click()
            assert p.evaluate("i=>!otherActive(state)&&state.x===OTHER_GATES[i].x&&state.z===OTHER_GATES[i].z",i)
        p.reload()
        p.get_by_role("button",name="Continuar patrulla").click()
        assert p.evaluate("otherStudyCount(state)===3&&state.score===0")
        p.get_by_role("button",name="Pausa").click()
        p.get_by_role("button",name="Archivo del Otro Lado").click()
        assert p.locator("#card p").inner_text().count("Contraste archivado")==3
        assert not errors,errors
        browser.close()
        Path("qa-other-study-report.json").write_text(json.dumps({"studies":3,"method":"surface gate fixtures; actual H entry, keyboard traversal, gear selection, timed contrast, pause return and reload","runtime_errors":errors},ensure_ascii=False,indent=2))
print("PASS three Other Side studies")
