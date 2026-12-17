"""New county interiors and reality cases: position fixtures + actual controls. No campaign-play claim."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
import json
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
errors=[]
with ThreadingHTTPServer(("127.0.0.1",8799),partial(SimpleHTTPRequestHandler,directory=root)) as http:
    Thread(target=http.serve_forever,daemon=True).start()
    with sync_playwright() as pw:
        browser=pw.chromium.launch(args=["--enable-unsafe-swiftshader","--use-gl=angle","--use-angle=swiftshader"])
        p=browser.new_page(viewport={"width":1000,"height":650},reduced_motion="reduce")
        p.on("pageerror",lambda e: errors.append(str(e)))
        p.goto("http://127.0.0.1:8799/")
        p.get_by_role("button",name="Nueva campaña").click()
        p.wait_for_function("mode==='play'")
        p.set_default_timeout(20000)
        def walk(key,condition):
            p.keyboard.down(key)
            try:
                p.wait_for_function(condition,timeout=30000)
            finally:
                p.keyboard.up(key)
        for id in (3,4):
            title=p.evaluate("i=>COSMIC_CASES[i].title",id)
            p.get_by_role("button",name="Pausa").click()
            p.get_by_role("button",name="Expediente de realidad").click()
            p.get_by_role("button",name="Localizar: "+title).click()
            assert p.evaluate("i=>state.cosmic.target===i",id)
            # Fixture only at approach; all interior traversal uses keyboard.
            p.evaluate("""i=>{let b=COUNTY_INTERIORS[i+6],d=interiorDoor(b);state.x=d.x;state.z=d.z+1;state.yaw=Math.PI;state.driving=false;state.encounter=null;state.director.active=null;state.director.dread.active=null;state.nightmare.active=null;state.operations.active=null;state.cosmic.active=null}""",id)
            p.wait_for_function("i=>state.cosmic.seen.includes(i)",arg=id)
            p.get_by_role("button",name="Pausa").click()
            p.get_by_role("button",name="Expediente de realidad").click()
            p.get_by_role("button",name="Investigar: "+title).click()
            p.get_by_role("button",name="Iniciar investigación de realidad").click()
            walk("w",f"countyRoomAt(state.x,state.z)==={id+6}")
            p.screenshot(path=f"visual-living-{id}.png")
            walk("w",f"dist(state.x,state.z,shelterPoint({id},0).x,shelterPoint({id},0).z)<.7")
            p.keyboard.press("h")
            p.get_by_role("button",name="Conservar registro original").click()
            assert p.evaluate("state.cosmic.active.step===1")
            walk("s",f"state.z>=shelterPoint({id},1).z-.25")
            walk("d",f"state.x<=shelterPoint({id},1).x+.25")
            assert p.evaluate("i=>dist(state.x,state.z,shelterPoint(i,1).x,shelterPoint(i,1).z)<1.9",id)
            if id==3:
                # Orientation and equipment fixture; real simulation timer without fast-forward.
                p.evaluate("()=>{state.gear='recorder';let a=shelterAntenna();state.yaw=Math.atan2(a.x-state.x,a.z-state.z)}")
                p.wait_for_function("state.cosmic.done.includes(3)",timeout=30000)
            else:
                p.keyboard.press("h")
                p.get_by_role("button",name="Conservar ambos registros").click()
            assert p.evaluate("i=>state.cosmic.done.includes(i)&&state.cosmic.target===-1&&state.score===0",id)
        p.reload()
        p.get_by_role("button",name="Continuar patrulla").click()
        assert p.evaluate("state.cosmic.done.includes(3)&&state.cosmic.done.includes(4)")
        p.get_by_role("button",name="Pausa").click()
        p.get_by_role("button",name="Expediente de realidad").click()
        assert "[CONTRASTADO] La voz antes de la llamada" in p.locator("#card p").inner_text()
        assert "[CONTRASTADO] La caja que no estuvo aquí" in p.locator("#card p").inner_text()
        assert not errors,errors
        browser.close()
        Path("qa-living-county-report.json").write_text(json.dumps({"cases":[3,4],"method":"position fixtures at approaches; keyboard traversal through both rooms; gear/orientation fixture, real simulation timer; save reload","runtime_errors":errors},ensure_ascii=False,indent=2))
print("PASS new reality cases and interior traversal")
