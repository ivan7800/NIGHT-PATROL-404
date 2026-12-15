"""Native web end-to-end acceptance, using real HTTP and browser storage."""
from playwright.sync_api import sync_playwright
from pathlib import Path
import subprocess, sys, time, urllib.request
root = Path(__file__).resolve().parents[1]
server = subprocess.Popen([sys.executable, "-m", "http.server", "8765", "--bind", "127.0.0.1"], cwd=root)
url = "http://127.0.0.1:8765/"
try:
    for attempt in range(50):
        try:
            with urllib.request.urlopen(url, timeout=1) as r:
                assert r.status == 200
            break
        except Exception:
            time.sleep(.2)
    else:
        raise RuntimeError("HTTP server did not start")
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True, args=["--enable-unsafe-swiftshader", "--use-gl=angle", "--use-angle=swiftshader"])
        context = browser.new_context(viewport={"width":1000,"height":650})
        page = context.new_page()
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(url)
        page.get_by_role("button", name="Nueva campaña").click()
        assert "TURNO 1/14" in page.locator("#status").inner_text()
        assert page.evaluate("trafficAt().length===2")
        x0 = page.evaluate("trafficAt()[0].x")
        page.wait_for_function("(x)=>trafficAt()[0].x>x+0.4", arg=x0)
        assert "NOCHE 01" in page.locator("#patrolClock").inner_text()
        print("Renderer:", page.locator("body").get_attribute("data-renderer"))
        assert page.evaluate("canvas.height===240 && canvas.width===pixelSize()[0]")
        assert page.evaluate("ART.atlas.width===512 && ART.atlas.height===1024 && Object.keys(ART.cells).length===79")
        assert page.evaluate("FOREST.length>50 && worldSprites(state).some(s=>s.name==='person0')")
        assert page.evaluate("ARCH_ART.length===24 && ARCH_ART.every(o=>ART.cells[o.name] && o.fixed)")
        assert page.evaluate("['figure','door','orbit','mirror','bell','signal'].every(k=>[0,1,2].every(i=>ART.cells[k+'Motion'+i]))")
        assert page.evaluate("anomalyFrame('figure',0,false)!==anomalyFrame('figure',.5,false) && anomalyFrame('figure',0,true)===anomalyFrame('figure',12,true)")
        assert page.evaluate("worldSprites(state).some(s=>s.ground&&s.name==='contactShadow')")
        assert page.evaluate("document.getElementById('pixelWeather').height===240")
        assert page.evaluate("roomInfo.every(r=>['Sign','Window','Inside'].every(s=>ART.cells[r.kind+s]))")
        assert page.evaluate("carSprite({x:0,z:10},0,0,0,true).name==='policeFront' && carSprite({x:0,z:-10},0,0,0,true).name==='policeRear' && carSprite({x:10,z:0},0,0,0,true).name==='police' && carSprite({x:10,z:10},0,0,0,true).name==='policeFrontQ'")
        assert page.evaluate("getComputedStyle(canvas).imageRendering!=='auto'")
        page.screenshot(path="visual-after-patrol.png")
        # Save a controlled visual sample, without modifying campaign progression.
        pos=page.evaluate("({x:state.x,z:state.z,yaw:state.yaw,driving:state.driving})")
        page.evaluate("() => {state.x=1;state.z=-22;state.yaw=1.57;state.driving=false}")
        page.wait_for_timeout(250)
        page.screenshot(path="visual-after-diner.png")
        page.evaluate("p=>Object.assign(state,p)",pos)
        page.wait_for_timeout(100)
        page.wait_for_function("mix && audio.state==='running'", timeout=10000)
        assert page.evaluate("mix.engine.osc.frequency.value>0")
        assert page.evaluate("masterTarget()>0")
        page.locator("#volume").fill("25")
        assert page.locator("#volumeValue").inner_text() == "25%"
        assert page.evaluate("Math.abs(masterTarget()-.1625)<.001")
        page.locator("#sound").click()
        assert page.evaluate("muted && masterTarget()===0")
        page.wait_for_function("mix.master.gain.value < .005")
        page.locator("#sound").click()
        page.wait_for_function("mix.master.gain.value > .10")
        assert page.evaluate("JSON.parse(localStorage.getItem(AUDIO_KEY)).volume===.25")
        page.locator("#lights").click()
        assert page.locator("body").get_attribute("data-lights") == "on"
        page.keyboard.press("l")
        assert page.locator("#lights").get_attribute("aria-pressed") == "false"
        page.locator("#weather").click()
        assert page.locator("body").get_attribute("data-rain") == "off"
        page.locator("#weather").click()
        assert page.locator("#weather").get_attribute("aria-pressed") == "true"
        assert page.locator("#speedValue").inner_text() == "00"
        page.keyboard.down("w")
        page.wait_for_function("state.z > -22", timeout=25000)
        page.keyboard.up("w")
        assert int(page.locator("#speedValue").inner_text()) > 0
        assert page.evaluate("mix.engine.osc.frequency.value > 45")
        # The real first road traversal passes the first proximity trigger.
        assert page.evaluate("state.anomalySeen") == [0]
        assert page.evaluate("exposure(state)") == 10
        # Documenting while moving is disallowed.
        page.keyboard.press("r")
        assert page.locator("#modal").is_hidden()
        page.keyboard.down(" ")
        page.wait_for_function("Math.abs(speed)<.3", timeout=15000)
        page.keyboard.up(" ")
        page.locator("#act").click()
        assert "A PIE" in page.locator("#status").inner_text()
        page.keyboard.down("d")
        page.wait_for_function("state.x>=4.5", timeout=15000)
        page.keyboard.up("d")
        z = page.evaluate("state.z")
        if abs(z+18)>1.5:
            key = "w" if z < -18 else "s"
            page.keyboard.down(key)
            page.wait_for_function("Math.abs(state.z+18)<1.4", timeout=15000)
            page.keyboard.up(key)
        # Dispatch is a separate optional observation, not a campaign decision.
        assert page.evaluate("dispatches.length===14 && dispatches.every(d=>!blocked(d[1],d[2],.32))")
        assert page.evaluate("navigationLabel({x:0,z:0,yaw:0},0,10)==='↑ RECTO' && navigationLabel({x:0,z:0,yaw:0},10,0)==='→ DERECHA'")
        dispatch_return = page.evaluate("({x:state.x,z:state.z,yaw:state.yaw})")
        page.evaluate("() => {state.worldTime=18;state.x=-5;state.z=-12}")
        page.wait_for_function("dispatchAvailable(state)")
        page.keyboard.press("k")
        assert "El coche sin conductor" in page.locator("#card h1").inner_text()
        page.get_by_role("button", name="Avisar a la central y preservar el papel").click()
        assert page.evaluate("state.dispatchLog.length===1 && state.n===0 && state.score===0")
        page.keyboard.press("k")
        assert page.locator("#modal").is_hidden()
        page.keyboard.press("j")
        assert "El coche sin conductor" in page.locator("#card p").inner_text()
        page.get_by_role("button", name="Volver a la patrulla").click()
        page.locator("#pause").click()
        page.reload()
        page.get_by_role("button", name="Continuar patrulla").click()
        assert page.evaluate("dispatchDone(state) && state.dispatchLog.length===1")
        page.evaluate("p=>Object.assign(state,p)",dispatch_return)
        # Optional anomaly interaction from an explicit nearby fixture.
        anomaly_return = page.evaluate("({x:state.x,z:state.z,yaw:state.yaw})")
        page.evaluate("() => {state.x=-5;state.z=-31}")
        page.wait_for_function("document.body.dataset.anomaly==='near'")
        page.keyboard.press("r")
        assert page.locator("#card h1").inner_text() == "La silueta del arcén"
        page.get_by_role("button", name="Registrar observación sin atribuir una causa").click()
        assert page.evaluate("state.anomalyLog") == [0]
        page.keyboard.press("r")
        assert page.locator("#modal").is_hidden()
        assert page.evaluate("exposure(state)") == 10
        page.keyboard.press("j")
        assert "La silueta del arcén" in page.locator("#card p").inner_text()
        page.get_by_role("button", name="Volver a la patrulla").click()
        page.locator("#pause").click()
        page.reload()
        page.get_by_role("button", name="Continuar patrulla").click()
        assert page.evaluate("state.anomalyLog") == [0]
        assert page.evaluate("state.anomalySeen") == [0]
        page.evaluate("p => {Object.assign(state,p)}", anomaly_return)
        assert page.evaluate("anomalies.every(a=>!blocked(a.x,a.z,.32))")
        # Witness interaction: separate position fixture, then restore traversal position.
        original = page.evaluate("({x:state.x,z:state.z})")
        page.evaluate("() => {state.x=6;state.z=-22}")
        page.keyboard.press("g")
        assert page.locator("#card h1").inner_text() == "June Harper"
        assert "Propietaria del diner" in page.locator("#card p").inner_text()
        assert page.evaluate("PEOPLE.length===6 && FOLLOWUPS.length===14 && PEOPLE.every((p,i)=>ART.cells['person'+i])")
        page.get_by_role("button", name="¿Qué vio antes de que regresara la unidad?").click()
        assert "café del asiento" in page.locator("#card p").inner_text()
        page.get_by_role("button", name="Anotar respuesta").click()
        assert page.evaluate("state.interviewLog.length===1 && state.interviewLog[0].q===0")
        page.get_by_role("button", name="¿Qué vio antes de que regresara la unidad? · Anotada").click()
        page.get_by_role("button", name="Respuesta ya anotada · Volver").click()
        assert page.evaluate("state.interviewLog.length===1")
        page.screenshot(path="visual-rc4-witness-interview.png")
        page.get_by_role("button", name="Anotar declaración").click()
        page.keyboard.press("j")
        assert "June Harper" in page.locator("#card p").inner_text()
        page.get_by_role("button", name="Volver a la patrulla").click()
        page.locator("#pause").click()
        page.reload()
        page.get_by_role("button", name="Continuar patrulla").click()
        assert page.evaluate("state.witnessLog") == [0]
        assert page.evaluate("state.interviewLog.length===1")
        # All six doors are passable on foot but not by car; opposite walls block feet.
        assert page.evaluate("""() => buildings.slice(0,6).every((b,i)=>{
            let [x,z,w,d]=b,[dx,dz]=roomInfo[i].door,ex=x+dx*w/2,ez=z+dz*d/2;
            return !blocked(ex,ez,.32)&&blocked(ex,ez,1)&&blocked(x-dx*w/2,z-dz*d/2,.32)
        })""")
        # First interior: start near the doorway, walk through it using real input.
        page.evaluate("() => {state.x=6;state.z=-18;state.yaw=0}")
        page.keyboard.down("d")
        page.wait_for_function("roomAt(state.x,state.z)===0 && state.x>10.9", timeout=15000)
        page.keyboard.up("d")
        page.wait_for_function("document.body.dataset.indoors==='yes'")
        page.keyboard.press("h")
        assert "Diner de June" in page.locator("#card h1").inner_text()
        page.get_by_role("button", name="Anotar detalle del interior").click()
        page.keyboard.press("j")
        assert "recibo fechado mañana" in page.locator("#card p").inner_text()
        page.get_by_role("button", name="Volver a la patrulla").click()
        page.locator("#pause").click()
        page.reload()
        page.get_by_role("button", name="Continuar patrulla").click()
        assert page.evaluate("state.roomLog") == [0]
        page.keyboard.down("a")
        page.wait_for_function("state.x<6.5", timeout=15000)
        page.keyboard.up("a")
        page.wait_for_function("document.body.dataset.indoors==='no'")
        page.evaluate("p => {state.x=p.x;state.z=p.z}", original)
        page.locator("#inspect").click()
        assert "La unidad que nunca regresó" in page.locator("#card h1").inner_text()
        page.locator("#card button").first.click()
        page.get_by_role("button", name="Iniciar turno 2").click()
        assert page.evaluate("state.witnessLog") == [0]
        assert page.evaluate("state.roomLog") == [0]
        assert page.evaluate("state.anomalyLog") == [0]
        assert page.evaluate("exposure(state)") == 10
        assert page.evaluate("state.dispatchLog.length===1 && state.dispatchLog[0].n===0 && !state.dispatchActive")
        assert page.evaluate("state.interviewLog.length===1")
        assert page.evaluate("(()=>{let s=fresh(6,1,Array.from({length:6},(_,i)=>({case:missions[i][0],choice:missions[i][5],verified:i===0})),[0]);return witnessMemory(s,6).includes('conservaste las pruebas') && (s.log[0].verified=false,witnessMemory(s,6).includes('bajo reserva'))})()")
        # Fixture positions for remaining investigations: not a traversal test.
        assert page.evaluate('missions.length === 14 && witnesses.length === 14 && anomalies.length === 14')
        assert page.evaluate('missions.every(m=>!blocked(m[2],m[3],.32)) && witnesses.every(w=>!blocked(w[1],w[2],.32))')
        for i in range(1,14):
            page.evaluate("() => {let m=missions[state.n];state.x=m[2]-1;state.z=m[3];state.driving=false;save()}")
            page.locator("#inspect").click()
            page.locator("#card button").nth(page.evaluate("missions[state.n][7]")).click()
            if i<13:
                page.get_by_role("button", name=f"Iniciar turno {i+2}").click()
        assert "Testigo de la noche" in page.locator("#card h1").inner_text()
        assert "14/14" in page.locator("#card p").inner_text()
        assert page.evaluate("[[14,7],[14,1],[8,0],[5,0],[0,0]].map(([s,d])=>campaignEnding(s,d)[0])") == ["Archivo preservado","Testigo de la noche","El condado guarda silencio","La patrulla sin nombre","La señal te ha encontrado"]
        page.get_by_role("button", name="Nueva campaña").click()
        assert page.evaluate("state.anomalyLog") == []
        assert page.evaluate("exposure(state)") == 0
        # Controlled road encounter fixture, actual rendering and time progression.
        page.evaluate("() => {state.x=0;state.z=-70;state.yaw=0;state.cx=0;state.cz=-70;state.worldTime=12;speed=4;tickEncounter()}")
        assert page.evaluate("state.encounterIssued && state.encounter!==null")
        assert page.evaluate("worldSprites(state).some(s=>s.apparition)")
        page.wait_for_function("state.encounterLog.includes(0)",timeout=10000)
        page.screenshot(path="visual-rc3-road-apparition.png")
        page.keyboard.press("j")
        assert "El peatón de la cuneta" in page.locator("#card p").inner_text()
        paused = page.evaluate("state.worldTime")
        page.wait_for_timeout(250)
        assert page.evaluate("state.worldTime")==paused
        page.get_by_role("button", name="Volver a la patrulla").click()
        page.locator("#pause").click()
        page.reload()
        page.get_by_role("button", name="Continuar patrulla").click()
        assert page.evaluate("state.encounterIssued && state.encounterLog.includes(0)")
        page.evaluate("() => {state.worldTime=state.encounter.born+5.3;tickEncounter()}")
        assert page.evaluate("!state.encounter && state.encounterIssued && state.encounterLog.length===1")
        # Reset the independent clock for the following pre-existing incident fixture.
        page.evaluate("state.worldTime=0;state.incidents=[]")
        # Expanded world: traverse the former map boundary using real input.
        assert page.evaluate("WORLD_LIMIT===156 && OUTPOSTS.length===8 && OUTPOSTS.every(p=>!blocked(p.x,p.z,.32))")
        assert page.evaluate("!blocked(0,138,1) && blocked(4.6,138,.32) && blocked(0,157,.32)")
        page.evaluate("() => {state.x=0;state.z=90;state.yaw=0;state.cx=0;state.cz=90;state.cyaw=0;state.driving=true;speed=0}")
        page.keyboard.down("w")
        page.wait_for_function("state.z>104",timeout=25000)
        page.keyboard.up("w")
        page.keyboard.down(" ")
        page.wait_for_function("Math.abs(speed)<.3",timeout=15000)
        page.keyboard.up(" ")
        # Evidence fixture verifies site registration, not a full traversal.
        page.evaluate("() => {state.x=-32;state.z=109;state.driving=false}")
        page.wait_for_function("state.outpostSeen.includes(0)")
        page.keyboard.press("h")
        assert "Bosque de los postes" in page.locator("#card h1").inner_text()
        page.get_by_role("button", name="Archivar hallazgo").click()
        assert page.evaluate("state.outpostLog.length===1 && state.n===0 && state.score===0")
        page.keyboard.press("h")
        page.get_by_role("button", name="Hallazgo ya archivado · Volver").click()
        assert page.evaluate("state.outpostLog.length===1")
        page.keyboard.press("j")
        assert "HALLAZGOS DE CAMPO (1/8)" in page.locator("#card p").inner_text()
        page.get_by_role("button", name="Volver a la patrulla").click()
        page.locator("#pause").click()
        page.reload()
        page.get_by_role("button", name="Continuar patrulla").click()
        assert page.evaluate("state.outpostLog.includes(0) && state.z>100")
        page.screenshot(path="visual-rc5-forest.png")
        page.evaluate("() => {state.x=0;state.z=-45;state.cx=0;state.cz=-45;state.yaw=0;state.cyaw=0;state.driving=true;state.worldTime=0;state.incidents=[]}")
        # Isolated traffic fixture: place the player ahead of one car and check braking.
        page.evaluate("() => {state.x=5;state.z=2.05;state.cx=5;state.cz=2.05;state.traffic[0]={x:0,v:7.5}}")
        page.wait_for_function("state.traffic[0].v<.3", timeout=10000)
        assert page.evaluate("state.traffic[0].x<2")
        # Timed event threshold and paused clock are checked without waiting 32 seconds.
        page.evaluate("state.worldTime=31.98")
        page.wait_for_function("state.incidents.includes(0)")
        page.keyboard.press("j")
        assert "AVISOS DEL TURNO" in page.locator("#card p").inner_text()
        assert "Central:" in page.locator("#card p").inner_text()
        paused = page.evaluate("state.worldTime")
        page.wait_for_timeout(300)
        assert page.evaluate("state.worldTime") == paused
        page.get_by_role("button", name="Volver a la patrulla").click()
        # Legacy six-night save format resumes without losing progress.
        # Stop the live session first: otherwise a visibilitychange pause or periodic autosave can overwrite the fixture.
        page.locator("#pause").click()
        page.get_by_role("button", name="Menú principal").click()
        page.evaluate("""() => {let old=fresh(5,3,Array.from({length:5},()=>({case:"Caso anterior",choice:"Registro conservado"})));delete old.witnessLog;delete old.roomLog;delete old.anomalySeen;delete old.anomalyLog;delete old.worldTime;delete old.incidents;delete old.traffic;localStorage.setItem(SAVE,JSON.stringify(old))}""")
        page.reload()
        page.get_by_role("button", name="Continuar patrulla").click()
        status = page.locator("#status").inner_text()
        assert "TURNO 6/14" in status, status
        assert page.evaluate("state.score===3 && state.log.length===5 && Array.isArray(state.anomalyLog)")
        assert page.evaluate("trafficAt().length===2 && state.worldTime>=0 && Array.isArray(state.incidents)")
        page.locator("#pause").click()
        page.get_by_role("button", name="Menú principal").click()
        page.get_by_role("button", name="Nueva campaña").click()
        page.locator("#act").click()
        assert "A PIE" in page.locator("#status").inner_text()
        page.locator("#act").click()
        assert "PATRULLA" in page.locator("#status").inner_text()
        page.locator("#pause").click()
        page.reload()
        page.get_by_role("button", name="Continuar patrulla").click()
        assert "TURNO 1/14" in page.locator("#status").inner_text()
        page.wait_for_function("navigator.serviceWorker.controller !== null", timeout=15000)
        assert page.locator("#volumeValue").inner_text() == "25%"
        assert page.evaluate("!muted")
        page.locator("#pause").click()
        assert page.evaluate("masterTarget()===0")
        page.wait_for_function("mix.master.gain.value < .005")
        page.get_by_role("button", name="Volver a la patrulla").click()
        # Free and tutorial sessions must never replace a campaign save.
        page.locator("#pause").click()
        page.get_by_role("button", name="Menú principal").click()
        campaign = page.evaluate("localStorage.getItem(SAVE)")
        page.get_by_role("button", name="Patrulla libre", exact=True).click()
        assert "PATRULLA LIBRE" in page.locator("#status").inner_text()
        page.locator("#pause").click()
        page.get_by_role("button", name="Cambiar destino").click()
        page.get_by_role("button", name="Sacristía de la iglesia").click()
        assert page.evaluate("state.n===4 && sessionKind==='free'")
        page.locator("#pause").click()
        page.get_by_role("button", name="Menú principal").click()
        assert page.evaluate("localStorage.getItem(SAVE)") == campaign
        page.get_by_role("button", name="Entrenamiento interactivo").click()
        assert "ENTRENAMIENTO 1/5" in page.locator("#tutorialHint").inner_text()
        page.keyboard.down("w")
        page.wait_for_function("tutorialStep===1", timeout=15000)
        page.keyboard.up("w")
        page.keyboard.down(" ")
        page.wait_for_function("tutorialStep===2", timeout=15000)
        page.keyboard.up(" ")
        page.locator("#act").click()
        page.wait_for_function("tutorialStep===3")
        # Final approach uses a position fixture; traversal covered earlier.
        page.evaluate("() => {state.x=6;state.z=-18}")
        page.wait_for_function("tutorialStep===4")
        page.locator("#inspect").click()
        assert "Entrenamiento completado" in page.locator("#card h1").inner_text()
        page.get_by_role("button", name="Menú principal").click()
        assert page.evaluate("localStorage.getItem(SAVE)") == campaign
        page.get_by_role("button", name="Opciones gráficas").click()
        page.get_by_role("button", name="Ahorro · 180p").click()
        page.wait_for_function("canvas.height===180")
        page.reload()
        assert page.evaluate("quality==='low'")
        page.get_by_role("button", name="Opciones gráficas").click()
        page.get_by_role("button", name="Detalle · 320p").click()
        page.wait_for_function("canvas.height===320")
        page.get_by_role("button", name="Opciones gráficas").click()
        page.get_by_role("button", name="Equilibrado · 240p").click()
        page.get_by_role("button", name="Continuar patrulla").click()
        context.set_offline(True)
        page.reload()
        page.get_by_role("button", name="Continuar patrulla").click()
        assert "TURNO 1/14" in page.locator("#status").inner_text()
        page.screenshot(path="native-web-qa.png")
        assert not errors, errors
        print("PASS: native web campaign, first traversal, vehicle, persistence, offline, witness interview and journal, room doors, first interior traversal and persistent notes, anomaly proximity, documentation, deduplication and reset, fourteen-night progression, five ending rules and legacy saves, Web Audio graph, volume, mute, pause and settings persistence, moving traffic, braking, timed incidents and pause clock, pixel atlas, internal resolution and sprite placement, isolated free patrol, tutorial and graphics settings")
        browser.close()
finally:
    server.terminate()
