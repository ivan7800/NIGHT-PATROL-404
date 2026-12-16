"""Optional frequency investigations: position fixtures + actual controls. No campaign-play claim."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
import json
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
errors=[]
with ThreadingHTTPServer(("127.0.0.1",8798),partial(SimpleHTTPRequestHandler,directory=root)) as http:
    Thread(target=http.serve_forever,daemon=True).start()
    with sync_playwright() as pw:
        browser=pw.chromium.launch(args=["--enable-unsafe-swiftshader","--use-gl=angle","--use-angle=swiftshader"])
        p=browser.new_page(viewport={"width":1000,"height":650},reduced_motion="reduce")
        p.on("pageerror",lambda e: errors.append(str(e)))
        p.goto("http://127.0.0.1:8798/")
        p.get_by_role("button",name="Nueva campaña").click()
        p.wait_for_function("mode==='play'")
        assert p.evaluate("state.beyond.arcs.length===4 && state.beyond.target===-1")
        assert p.evaluate("""()=>{let s=normalizeCampaign(fresh());s.beyond={arcs:[{step:9},{step:3},{step:3,verified:true}],target:99};restoreBeyond(s);return s.beyond.arcs.map(a=>a.step).join(',')==='0,2,3,0'&&s.beyond.target===-1}""")
        # All authored points must be walkable; even-night alternate also checked.
        points=p.evaluate("""()=>{let s=normalizeCampaign(fresh());return BEYOND_CASES.flatMap(c=>[0,1,2].map(step=>{let p=beyondPoint(c,step,s);return [p.label,p.x,p.z,blocked(p.x,p.z,.32)]})).concat([(()=>{s.n=1;let p=beyondPoint(BEYOND_CASES[0],0,s);return [p.label,p.x,p.z,blocked(p.x,p.z,.32)]})()])}""")
        assert not any(v[3] for v in points),points
        assert p.evaluate("()=>{for(const p of BEYOND_STATIONS){for(const driving of [false,true]){const s=fresh();s.driving=driving;s.x=s.cx=p.x;s.z=s.cz=p.z-1.45;if(!blocked(s.x,s.z,driving?1:.32))return false;let t=parseBackup(backupText(s));if(blocked(t.x,t.z,driving?1:.32)||blocked(t.cx,t.cz,1)||dist(s.x,s.z,t.x,t.z)>4)return false;const u=parseBackup(backupText(t));if(u.x!==t.x||u.z!==t.z||u.cx!==t.cx||u.cz!==t.cz)return false}}return true}")
        p.get_by_role("button",name="Pausa").click()
        p.get_by_role("button",name="Beyond · Archivo de frecuencias").click()
        assert p.get_by_role("button",name="Guiar: La cinta que respira").count()==1
        assert p.get_by_role("button",name="Guiar: El observador del horizonte").count()==0
        p.get_by_role("button",name="Guiar: La cinta que respira").click()
        p.evaluate("""()=>{let q=beyondGoal(state);state.x=q.x;state.z=q.z;state.driving=false;state.encounter=null;state.director.dread.active=null}""")
        p.keyboard.press("h")
        p.get_by_role("button",name="Registrar testimonio").click()
        assert p.evaluate("state.beyond.arcs[0].step===1")
        p.evaluate("""()=>{let q=beyondGoal(state);state.x=q.x;state.z=q.z;state.gear='flashlight';state.director.dread.active=null;state.nightmare.active=null;state.encounter=null}""")
        p.keyboard.press("h")
        assert p.evaluate("beyondRecording===null")
        p.evaluate("state.gear='recorder'")
        p.keyboard.press("h")
        p.wait_for_function("beyondRecording!==null")
        # Cancel by movement, then actually wait for the real simulation to complete.
        p.evaluate("state.x+=1")
        p.wait_for_function("beyondRecording===null")
        p.evaluate("state.x-=1")
        p.keyboard.press("h")
        p.wait_for_function("state.beyond.arcs[0].step===2",timeout=20000)
        p.evaluate("""()=>{let q=beyondGoal(state);state.x=q.x;state.z=q.z}""")
        p.keyboard.press("h")
        p.get_by_role("button",name="Custodiar 7-B y conservar el patrón de siete pulsos").click()
        p.get_by_role("button",name="Volver a la patrulla").click()
        assert p.evaluate("state.beyond.arcs[0].verified===true&&state.score===0&&state.beyond.target===-1")
        p.reload()
        p.get_by_role("button",name="Continuar patrulla").click()
        assert p.evaluate("state.beyond.arcs[0].step===3&&state.beyond.arcs[0].verified")
        assert p.evaluate("""()=>{let s=normalizeCampaign(fresh());s.beyond.arcs[0]={step:3,verified:false};return beyondEpilogue(s).includes(BEYOND_CASES[0].bad)&&Object.keys(ART.cells).length===256&&new Set(Object.values(ART.cells).map(c=>c.join(','))).size===256}""")
        p.get_by_role("button",name="Pausa").click()
        p.get_by_role("button",name="Configuración de servicio").click()
        p.locator("#retroScreenOption").check()
        assert p.evaluate("document.body.dataset.retro==='yes'")
        p.get_by_role("button",name="Volver",exact=True).click()
        p.screenshot(path="visual-beyond-crt.png")
        p.reload()
        assert p.evaluate("retroScreen===true")
        assert not errors,errors
        browser.close()
        Path("qa-beyond-report.json").write_text(json.dumps({"points":points,"runtime_errors":errors,"route":"position fixtures + actual controls; one case completed; CRT persistence"},ensure_ascii=False,indent=2))
print("PASS Beyond scene, recording, persistence, atlas and CRT")
