"""Continuous campaign routes through one or both acts. Inputs only, no scene setup, clock advance
or saves injected. Uses read-only knowledge of the map and solutions to navigate.
Allow at least an hour on a software renderer. Run separately from the smoke tests.
"""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
from threading import Thread
import time

from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeout

# Two short first-act runs and three full runs cover all narrative outcomes.
# Every run starts with an empty browser profile and a new patrol.
config = {
    "archive": (14, True, "Archivo preservado", 15, "El archivo del horizonte"),
    "witness": (12, False, "Testigo de la noche", 9, "La conspiración bajo reserva"),
    "silence": (7, False, "El condado guarda silencio", 0, "El condado que se borró"),
    "nameless": (4, False, "La patrulla sin nombre", None, None),
    "signal": (0, False, "La señal te ha encontrado", None, None)
}
variant=os.environ.get("NP404_ROUTE","archive")
classic_target,signals,first_expected,second_target,second_expected=config[variant]
root = Path(__file__).resolve().parents[1]
planner = (root/'tests/route.js').read_text(encoding="utf-8")
report = dict(variant=variant,method="Automated keyboard and UI. Read-only map and case knowledge. No teleportation.",
              status="FALLIDO",nights=[],errors=[],segments=0,replans=0)

def click(label):
    page.get_by_role("button",name=label,exact=True).click(timeout=12000)

def move(axis, target):
    """Short corrections are made at walking speed, long legs use Shift."""
    for attempt in range(5):
        position=page.evaluate("state."+axis)
        delta=target-position
        if abs(delta)<.20:
            return True
        key=("d" if delta>0 else "a") if axis=="x" else ("w" if delta>0 else "s")
        sign=1 if delta>0 else -1
        fast=abs(delta)>3
        if fast:
            page.keyboard.down("Shift")
        page.keyboard.down(key)
        try:
            last=position
            until=time.monotonic()+abs(delta)*.55+15
            while time.monotonic()<until:
                try:
                    page.wait_for_function("([a,b,d])=>(state[a]-b)*d>=-.10",
                                           arg=[axis,target,sign],timeout=1400)
                    break
                except PlaywrightTimeout:
                    pos=page.evaluate("state."+axis)
                    if abs(pos-last)<.01:
                        return False
                    last=pos
        finally:
            page.keyboard.up(key)
            if fast:
                page.keyboard.up("Shift")
        report["segments"]+=1
    return False

def walk(x,z):
    for attempt in range(12):
        if attempt:
            report["replans"]+=1
        here=page.evaluate("()=>[state.x,state.z,state.yaw,state.driving,mode]")
        assert here[2:]==[0,False,"play"],here
        waypoints=page.evaluate(planner,[x,z,attempt>0])
        for a,b in waypoints:
            if not move('x',a) or not move('z',b):
                break
        else:
            if page.evaluate("([x,z])=>Math.hypot(state.x-x,state.z-z)<1.9",[x,z]):
                return
    raise AssertionError(("Cannot reach goal",x,z,here))

def tool(label):
    page.keyboard.press("i")
    click(label)
    click("Utilizar herramienta")

def snap(n):
    page.screenshot(path=f"visual-route-{n:02}.png")

def record(n,choice):
    here=page.evaluate("""()=>({x:state.x,z:state.z,driving:state.driving,
        signals:state.anomalyLog.length,rooms:state.interiorLog.length,
        reports:state.countyReports.length,creatures:state.beastLog.length})""")
    entry=dict(night=n,decision=choice,arrival=here,elapsed=round(time.monotonic()-start,2))
    report["nights"].append(entry)
    print(entry,flush=True)
    assert not report["errors"],report["errors"]

def main():
    click("Opciones gráficas")
    click("Ahorro · 180p")
    click("Nueva campaña")
    for n in range(1,15):
        page.wait_for_function("n=>mode==='play' && state.driving && state.n===n-1",arg=n)
        # Drive the first approach. The rest of the route is on foot.
        if n==1:
            page.keyboard.down('w')
            page.wait_for_function("state.z>-42")
            page.keyboard.up('w')
            page.keyboard.down("Space")
            page.wait_for_function("Math.abs(speed)<.25")
            page.keyboard.up("Space")
        page.keyboard.press("e")
        if signals and n in [1,2,6,7,8,12,13,14]:
            walk(0,page.evaluate("anomalies[state.n].z"))
            page.keyboard.press("r")
            click("Registrar observación sin atribuir una causa")
        x,z,solution=page.evaluate("correct=>{const m=mission();return [m[2],m[3],m[5+(correct?m[7]:1-m[7])]]}",n<=classic_target)
        walk(x,z)
        page.keyboard.press("f")
        snap(n)
        record(n,solution)
        click(solution)
        if n<14:
            click("Iniciar turno "+str(n+1))
    first=page.locator("#dialogTitle").inner_text()
    assert first==first_expected,first
    assert page.evaluate("state.story.classicScore")==classic_target
    report["first_ending"]=first
    snap(31)
    if second_target is None:
        page.reload()
        click("Continuar patrulla")
        assert page.locator("#dialogTitle").inner_text()==first_expected
        assert len(report["nights"])==14 and not report["errors"]
        report["status"]="VERIFICADO"
        return
    click("Continuar: The Blackwood Conspiracy")
    for n in range(15,31):
        click("Iniciar investigación")
        page.wait_for_function("n=>mode==='play' && state.story.index===n-15",arg=n)
        if n==15:
            page.keyboard.press("e")
        x,z,kind,idx=page.evaluate("""()=>{const c=CONSPIRACY[state.story.index],p=storyPoint(c);
            return [p.x,p.z,c[2],c[3]]}""")
        verify=n!=28 and (n<=14+second_target or second_target==15)
        if verify and kind=="interior":
            ep=page.evaluate("i=>interiorEvidence(COUNTY_INTERIORS[i])",idx)
            walk(ep["x"],ep["z"])
            page.keyboard.press("h")
            click("Archivar nota interior")
        if verify and kind=="report":
            for dx in (6,0):
                walk(x+dx,z)
                page.keyboard.press("h")
                click("Registrar evidencia de distrito")
            click("Cerrar expediente de distrito")
        if verify and n==17:
            walk(-352,440)
            tool("Cámara")
            click("Volver a la patrulla")
        if verify and n==18:
            walk(x,z)
            tool("Grabadora")
            page.wait_for_function("state.audioLog.includes(2)")
        if verify and n==19:
            walk(705,441)
            page.keyboard.press("u")
            page.wait_for_function("state.beastLog.includes(2)")
        if verify and n==24:
            walk(-392,-786)
            tool("Detector EMF")
            page.wait_for_function("state.beastLog.includes(5)")
        if verify and n==25:
            walk(467,-860)
            tool("Prismáticos")
            page.wait_for_function("state.beastLog.includes(6)")
            page.keyboard.press("u")
        if verify and n==29:
            page.keyboard.press("j")
            click("Mesa de conexiones")
            click("Papel carbón")
            click("Cotejar · La segunda firma")
            click("Puesto de control UMBRAL")
            click("Cotejar · El paciente sin rostro")
            click("Casa central de Hollow Creek")
            click("Volver a la patrulla")
        walk(x,z)
        page.keyboard.press("f")
        snap(n)
        # Reserve the route loop for the dedicated two-pass driving regression.
        choice="Remitir informe contrastado" if verify else "Cerrar sin contrastar"
        record(n,choice)
        click(choice)
    second=page.locator("#dialogTitle").inner_text()
    assert second==second_expected,second
    report["second_ending"]=second
    snap(32)
    page.reload()
    click("Continuar patrulla")
    assert page.locator("#dialogTitle").inner_text()==second
    assert page.evaluate("()=>[state.story.index,storyScore(state),state.story.classicScore]")==[16,second_target,classic_target]
    assert len(report["nights"])==30 and not report["errors"],report
    report["status"]="VERIFICADO"

with ThreadingHTTPServer(("127.0.0.1",8799),partial(SimpleHTTPRequestHandler,directory=root)) as http, sync_playwright() as pw:
    Thread(target=http.serve_forever,daemon=True).start()
    browser=pw.chromium.launch(args=["--enable-unsafe-swiftshader","--use-gl=angle","--use-angle=swiftshader"])
    page=browser.new_page(viewport={"width":1000,"height":650},reduced_motion="reduce")
    page.on("pageerror",lambda e:report["errors"].append(str(e)))
    start=time.monotonic()
    try:
        page.goto("http://127.0.0.1:8799/")
        main()
    except Exception as exc:
        report["errors"].append(str(exc))
        print(page.evaluate("()=>[state?.x,state?.z,mode,radio,document.getElementById('card').innerText]"),flush=True)
        snap(99)
        raise
    finally:
        report["elapsed_seconds"]=round(time.monotonic()-start,2)
        (root/"qa-route-report.json").write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding="utf-8")
        browser.close()
        http.shutdown()
