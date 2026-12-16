"""Field operations: position fixtures + actual controls. No campaign-play claim."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
import json
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
errors=[]
with ThreadingHTTPServer(("127.0.0.1",8801),partial(SimpleHTTPRequestHandler,directory=root)) as http:
    Thread(target=http.serve_forever,daemon=True).start()
    with sync_playwright() as pw:
        browser=pw.chromium.launch(args=["--enable-unsafe-swiftshader","--use-gl=angle","--use-angle=swiftshader"])
        p=browser.new_page(viewport={"width":1000,"height":650},reduced_motion="reduce")
        p.on("pageerror",lambda e: errors.append(str(e)))
        p.goto("http://127.0.0.1:8801/")
        p.get_by_role("button",name="Nueva campaña").click()
        p.wait_for_function("mode==='play'")
        p.set_default_timeout(20000)
        def walk(key,condition):
            p.keyboard.down(key)
            try:
                p.wait_for_function(condition,timeout=30000)
            finally:
                p.keyboard.up(key)
        def accept(title):
            p.get_by_role("button",name="Pausa").click()
            p.get_by_role("button",name="Operaciones especiales",exact=True).click()
            p.get_by_role("button",name=title,exact=True).click()
            p.get_by_role("button",name="Aceptar operación").click()
        accept("La unidad que nunca salió")
        # Exterior approach fixture; the depot traversal uses actual keyboard.
        p.evaluate("""()=>{let b=COUNTY_INTERIORS[10],d=interiorDoor(b);state.x=d.x;state.z=d.z+1;state.yaw=Math.PI;state.driving=false;state.encounter=null;state.director.active=null;state.director.dread.active=null;state.nightmare.active=null}""")
        walk("w","dist(state.x,state.z,782,-472.76)<.7")
        p.keyboard.press("h")
        p.get_by_role("button",name="Registrar primera evidencia").click()
        walk("s","state.z>=-458.25")
        p.keyboard.press("i")
        p.get_by_role("button",name="Cámara",exact=True).click()
        p.get_by_role("button",name="Volver a la patrulla").click()
        p.wait_for_function("state.operations.active.stage===2",timeout=30000)
        p.screenshot(path="visual-field-reconstruction.png")
        walk("d","state.x<=774.4")
        p.keyboard.press("h")
        p.get_by_role("button",name="Conservar ambas horas y declarar la contradicción").click()
        assert p.evaluate("state.operations.fieldResults[0]===2")
        accept("La vigilancia del relevo")
        # Vehicle approach fixture, actual acceleration and braking.
        p.evaluate("()=>{state.x=state.cx=-390;state.z=state.cz=472;state.yaw=state.cyaw=Math.PI/2;state.driving=true;speed=0}")
        walk("w","state.x>=-386")
        p.keyboard.down("Space")
        try:
            p.wait_for_function("Math.abs(speed)<.05",timeout=15000)
        finally:
            p.keyboard.up("Space")
        p.wait_for_function("state.operations.active.progress>=2.2",timeout=20000)
        p.screenshot(path="visual-field-watch.png")
        p.wait_for_function("state.operations.active.stage===1",timeout=20000)
        p.keyboard.press("e")
        assert p.evaluate("!state.driving")
        walk("a","state.z>=471.8")
        walk("w","state.x>=-377.4")
        p.keyboard.press("h")
        p.get_by_role("button",name="Registrar primera evidencia").click()
        walk("w","state.x>=-370.5")
        p.keyboard.press("h")
        p.get_by_role("button",name="Conservar la vigilancia y el registro como fuentes incompatibles").click()
        assert p.evaluate("state.operations.fieldResults.join(',')==='2,2'&&state.score===0")
        p.reload()
        p.get_by_role("button",name="Continuar patrulla").click()
        assert p.evaluate("state.operations.fieldResults.join(',')==='2,2'")
        p.get_by_role("button",name="Pausa").click()
        p.get_by_role("button",name="Operaciones especiales",exact=True).click()
        assert "CONEXIONES" in p.locator("#card p").inner_text()
        assert not errors,errors
        browser.close()
        Path("qa-field-operations-report.json").write_text(json.dumps({"operations":[4,5],"method":"exterior and road approach fixtures; keyboard walking/driving/braking; gear menu; elapsed measurements; actual choices and reload","runtime_errors":errors},ensure_ascii=False,indent=2))
print("PASS two new police operations")
