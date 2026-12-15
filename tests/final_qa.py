"""RC8 release checks: file backup round-trip, input-driven travel and optional content invariants.
The controlled data fixtures are not a complete manual playthrough."""
from pathlib import Path
import subprocess, sys, time, urllib.request, json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
server=subprocess.Popen([sys.executable,"-m","http.server","8767","--bind","127.0.0.1"],cwd=root)
url="http://127.0.0.1:8767/"
report={"environment":"CI Chromium; real HTTP; controlled fixtures explicitly identified","checks":{}}
def mark(name):
    report["checks"][name]="PASS"
    print("PASS:",name)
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
        context=browser.new_context(viewport={"width":1000,"height":650},accept_downloads=True)
        page=context.new_page()
        errors=[]
        page.on("pageerror",lambda e: errors.append(str(e)))
        page.goto(url)
        page.get_by_role("button",name="Nueva campaña").click()
        # Real keyboard drive along the north road, crossing the old boundary.
        page.keyboard.down("w")
        try:
            page.wait_for_function("state.z>120",timeout=60000)
        finally:
            page.keyboard.up("w")
        page.keyboard.down(" ")
        try:
            page.wait_for_function("Math.abs(speed)<.3",timeout=15000)
        finally:
            page.keyboard.up(" ")
        assert page.evaluate("state.z>120 && state.z<=WORLD_LIMIT && state.driving")
        mark("real continuous driving from spawn to expanded north road")
        # 2.0: drive farther using actual input, not a teleport.
        page.keyboard.down("w")
        try:
            page.wait_for_function("state.z>400",timeout=90000)
        finally:
            page.keyboard.up("w")
        page.keyboard.down(" ")
        try:
            page.wait_for_function("Math.abs(speed)<.3",timeout=15000)
        finally:
            page.keyboard.up(" ")
        assert page.evaluate("state.z>400 && activeSectors.length<=9 && sectorCache.size<=36 && sectorIndex(state.z)>=11")
        assert page.evaluate("(()=>{let a=JSON.stringify(sectorData(0,0));for(let i=0;i<16;i++)for(let j=0;j<16;j++)sectorData(i,j);return a===JSON.stringify(sectorData(0,0))&&sectorCache.size<=36})()")
        assert page.evaluate("!blocked(0,900,1)&&blocked(0,1021,1)&&DISTRICTS.length===9")
        page.screenshot(path="visual-v20-sector-road.png")
        mark("actual crossing multiple streamed sectors; deterministic regeneration and bounded cache")
        # District content fixture: all evidence points physically accessible.
        assert page.evaluate("COUNTY_SITES.length===12 && COUNTY_SITES.every(p=>[0,1].every(k=>{let c=countyClue(p,k);return !blocked(c.x,c.z,.32)}))")
        assert page.evaluate("COUNTY_SITES.every(p=>sectorData(sectorIndex(p.x),sectorIndex(p.z)).boxes.length>0)")
        mark("twelve authored sites and twenty-four passable evidence points")
        page.locator("#pause").click()
        page.get_by_role("button",name="Menú principal").click()
        saved=page.evaluate("JSON.parse(localStorage.getItem(SAVE))")
        page.get_by_role("button",name="Copias de seguridad").click()
        with page.expect_download() as download:
            page.get_by_role("button",name="Exportar campaña").click()
        exported=Path(download.value.path()).read_bytes()
        assert json.loads(exported)["campaign"]==saved
        page.get_by_role("button",name="Volver").click()
        # Reject malformed file without touching the actual campaign.
        page.locator("#backupInput").set_input_files({"name":"bad.json","mimeType":"application/json","buffer":b'{"bad":1}'})
        page.get_by_text("Copia rechazada",exact=True).wait_for()
        assert page.evaluate("JSON.parse(localStorage.getItem(SAVE))")==saved
        page.get_by_role("button",name="Volver").click()
        page.locator("#backupInput").set_input_files({"name":"valid.json","mimeType":"application/json","buffer":exported})
        page.get_by_text("Confirmar restauración",exact=True).wait_for()
        page.get_by_role("button",name="Cancelar").click()
        assert page.evaluate("JSON.parse(localStorage.getItem(SAVE))")==saved
        # A different valid local campaign must only change after confirmation.
        page.evaluate("localStorage.setItem(SAVE,JSON.stringify(fresh()))")
        page.locator("#backupInput").set_input_files({"name":"valid.json","mimeType":"application/json","buffer":exported})
        page.get_by_text("Confirmar restauración",exact=True).wait_for()
        assert page.evaluate("load().z===-45")
        page.get_by_role("button",name="Restaurar campaña").click()
        page.get_by_text("Campaña restaurada",exact=True).wait_for()
        assert page.evaluate("JSON.parse(localStorage.getItem(SAVE))")==saved
        page.get_by_role("button",name="Menú principal").click()
        page.get_by_role("button",name="Continuar patrulla").click()
        assert page.evaluate("state.z>120")
        mark("actual JSON download, malformed rejection, cancel, confirmed import and resume")
        # Pure source-combination fixtures: each connection independently requires both sources.
        result=page.evaluate("""()=>{let tests=[];for(let i=0;i<6;i++){let s=fresh(13);s.roomLog=[i];if(i===0)s.dispatchLog=[{n:0,choice:0}];if(i===1)s.interviewLog=[{n:1,q:0,reply:'fixture'}];if(i===2)s.dispatchLog=[{n:2,choice:0}];if(i===3)s.dispatchLog=[{n:9,choice:0}];if(i===4)s.dispatchLog=[{n:4,choice:0}];if(i===5)s.outpostLog=[7];let yes=connectionReady(s,i);s.roomLog=[];tests.push(yes&&!connectionReady(s,i))}return tests}""")
        assert result==[True]*6,result
        assert page.evaluate("OUTPOSTS.every(p=>!blocked(p.x,p.z,.32)) && dispatches.every(d=>!blocked(d[1],d[2],.32))")
        assert page.evaluate("""()=>{let s=fresh(13);return ['linkLog','confidentialLog','outpostLog','interviewLog','dispatchLog','encounterLog'].every(k=>Array.isArray(s[k]))}""")
        mark("all six connection conditions and all optional evidence coordinates")
        # Visit all field evidence via position fixtures, exercise real UI and duplicate guard.
        page.evaluate("()=>{state.driving=false;state.outpostSeen=[];state.outpostLog=[];save()}")
        for i in range(8):
            page.evaluate("i=>{let p=OUTPOSTS[i];state.x=p.x;state.z=p.z}",i)
            page.keyboard.press("h")
            page.get_by_role("button",name="Archivar hallazgo").click()
            assert page.evaluate("i=>state.outpostLog.includes(i)",i)
        assert page.evaluate("state.outpostLog.length===8 && state.outpostSeen.length===8 && state.n===0 && state.score===0")
        page.keyboard.press("j")
        assert "HALLAZGOS DE CAMPO (8/8)" in page.locator("#card p").inner_text()
        page.screenshot(path="visual-rc8-full-field-journal.png")
        mark("all eight field evidence UI paths (position fixtures)")
        page.get_by_role("button",name="Atlas de Blackwood").click()
        page.get_by_role("button",name="Guiar: Cabaña de los niños").click()
        assert page.evaluate("state.countyTarget===0")
        # UI fixture, not a traversal to the district.
        for k in range(2):
            page.evaluate("k=>{let c=countyClue(COUNTY_SITES[0],k);state.x=c.x;state.z=c.z;state.driving=false}",k)
            page.keyboard.press("h")
            page.get_by_role("button",name="Registrar evidencia de distrito").click()
        page.get_by_role("button",name="Cerrar expediente de distrito").click()
        assert page.evaluate("state.countyEvidence.length===2 && state.countyReports.includes(0) && state.countyTarget===-1")
        page.locator("#pause").click()
        page.reload()
        page.get_by_role("button",name="Continuar patrulla").click()
        assert page.evaluate("state.countyEvidence.length===2 && state.countyReports.includes(0)")
        page.screenshot(path="visual-v21-ashwood-cabin.png")
        mark("district navigation, evidence pair, report closure and reload")
        # All walk-in doors and evidence paths are geometrically valid.
        assert page.evaluate("""()=>COUNTY_INTERIORS.every(p=>{let d=interiorDoor(p),e=interiorEvidence(p);return !blocked(d.x,d.z,.32)&&blocked(d.x,d.z,1)&&!blocked(e.x,e.z,.32)&&blocked(p.x+p.w/2,p.z,.32)})""")
        # Actual keyboard traversal into the police station from a door approach fixture.
        page.evaluate("()=>{let p=COUNTY_INTERIORS[0],d=interiorDoor(p);state.x=d.x;state.z=d.z+1.6;state.yaw=Math.PI;state.driving=false}")
        page.keyboard.down("w")
        try:
            page.wait_for_function("countyRoomAt(state.x,state.z)===0 && Math.abs(state.z-interiorEvidence(COUNTY_INTERIORS[0]).z)<1.9",timeout=20000)
        finally:
            page.keyboard.up("w")
        page.keyboard.press("h")
        assert "Comisaría de Blackwood" in page.locator("#card h1").inner_text()
        page.get_by_role("button",name="Archivar nota interior").click()
        assert page.evaluate("state.interiorLog.includes(0)")
        page.keyboard.press("h")
        page.get_by_role("button",name="Consultar expedientes de distrito").click()
        assert "Atlas de Blackwood" in page.locator("#card h1").inner_text()
        page.get_by_role("button",name="Volver a la patrulla").click()
        page.screenshot(path="visual-v22-station-interior.png")
        # Remaining rooms: controlled evidence-position fixtures, not full traversal.
        for i in range(1,7):
            page.evaluate("i=>{let e=interiorEvidence(COUNTY_INTERIORS[i]);state.x=e.x;state.z=e.z;state.driving=false}",i)
            page.keyboard.press("h")
            page.get_by_role("button",name="Archivar nota interior").click()
        assert page.evaluate("state.interiorLog.length===7")
        page.keyboard.press("j")
        assert "INTERIORES DE DISTRITO (7/7)" in page.locator("#card p").inner_text()
        page.get_by_role("button",name="Volver a la patrulla").click()
        page.locator("#pause").click()
        page.reload()
        page.get_by_role("button",name="Continuar patrulla").click()
        assert page.evaluate("state.interiorLog.length===7 && countyRoomAt(state.x,state.z)===6")
        mark("seven room collision/evidence checks, actual station entrance, station atlas and reload")
        # Equipment: independent evidence records, real framing and recording clock.
        page.evaluate("()=>{let p=gearTarget(COUNTY_SITES[0]);state.x=p.x;state.z=p.z+12;state.yaw=Math.PI;state.driving=false}")
        page.keyboard.press("i")
        page.get_by_role("button",name="Linterna",exact=False).click()
        page.get_by_role("button",name="Utilizar herramienta").click()
        assert page.evaluate("state.flashlight && flashlightPower(state)===1")
        page.keyboard.press("i")
        page.get_by_role("button",name="Prismáticos",exact=True).click()
        page.get_by_role("button",name="Utilizar herramienta").click()
        assert page.evaluate("zoomFactor(state)===1.8")
        page.keyboard.press("u")
        assert page.evaluate("zoomFactor(state)===1")
        page.keyboard.press("i")
        page.get_by_role("button",name="Cámara",exact=True).click()
        page.get_by_role("button",name="Utilizar herramienta").click()
        assert "Fotografía de campo" in page.locator("#card h1").inner_text()
        assert page.evaluate("state.photoLog.includes(0) && gearImage.startsWith('data:image/png')")
        with page.expect_download() as shot:
            page.get_by_role("button",name="Descargar fotografía").click()
        assert Path(shot.value.path()).read_bytes()[:8] == bytes([137,80,78,71,13,10,26,10])
        page.get_by_role("button",name="Volver a la patrulla").click()
        page.keyboard.press("i")
        page.get_by_role("button",name="Grabadora",exact=True).click()
        page.get_by_role("button",name="Utilizar herramienta").click()
        page.wait_for_function("state.audioLog.includes(0)",timeout=12000)
        page.keyboard.press("i")
        page.get_by_role("button",name="Detector EMF",exact=True).click()
        page.get_by_role("button",name="Utilizar herramienta").click()
        page.wait_for_function("document.getElementById('gearHint').textContent.includes('EMF ') && state.gear==='emf'")
        assert page.evaluate("emfReading(state)>70 && state.photoLog.length===1 && state.audioLog.length===1")
        page.locator("#pause").click()
        page.reload()
        page.get_by_role("button",name="Continuar patrulla").click()
        assert page.evaluate("state.photoLog.includes(0)&&state.audioLog.includes(0)&&state.gear==='emf'")
        mark("equipment light and zoom, framed PNG download, timed recording, detector and save")
        # Controlled perception fixture: exposure, thresholds, recovery, save.
        page.evaluate("()=>{let p=gearTarget(COUNTY_SITES[1]);state.x=p.x;state.z=p.z;state.driving=false;state.sanity=80.2;state.fractureLog=[]}")
        page.wait_for_function("state.sanity<80 && state.fractureLog.includes(0)",timeout=10000)
        assert page.evaluate("mindBand(state)==='strained' && worldSprites(state).some(v=>v.name==='mindShadow')")
        page.evaluate("()=>{state.sanity=40.2;state.fractureLog=[0,1]}")
        page.wait_for_function("state.sanity<=40 && state.fractureLog.includes(2)",timeout=10000)
        assert page.evaluate("worldSprites(state).some(v=>v.name==='mindStars')")
        page.screenshot(path="visual-v24-fractured-mind.png")
        page.locator("#pause").click()
        frozen=page.evaluate("state.sanity")
        page.wait_for_timeout(650)
        assert page.evaluate("state.sanity")==frozen
        page.get_by_role("button",name="Volver a la patrulla").click()
        page.evaluate("()=>{let p=interiorEvidence(COUNTY_INTERIORS[0]);state.x=p.x;state.z=p.z;state.driving=false}")
        page.keyboard.press("h")
        page.get_by_role("button",name="Descansar en la comisaría").click()
        assert page.evaluate("state.sanity===100 && state.fractureLog.length===3")
        # Actual driving across the loop threshold twice from a local position fixture.
        page.evaluate("()=>{state.x=LOOP.x;state.z=LOOP.gate;state.cx=state.x;state.cz=state.z;state.yaw=0;state.cyaw=0;state.driving=true;speed=0}")
        page.keyboard.press("h")
        page.get_by_role("button",name="Iniciar prueba de la milla").click()
        page.keyboard.down("w")
        try:
            page.wait_for_function("state.loopPasses===1",timeout=30000)
            page.wait_for_function("state.loopDone&&!state.loopActive",timeout=30000)
        finally:
            page.keyboard.up("w")
        assert page.evaluate("state.z>=LOOP.to && state.sanity<100 && state.score===0")
        page.locator("#pause").click()
        page.reload()
        page.get_by_role("button",name="Continuar patrulla").click()
        assert page.evaluate("state.loopDone&&state.fractureLog.length===3")
        mark("perception threshold, paused clock, station recovery and two real loop passes")
        # Eight authored encounters and 16 original atlas frames.
        assert page.evaluate("BESTIARY.length===8 && BESTIARY.every((p,i)=>ART.cells['beast'+i+'Frame0']&&ART.cells['beast'+i+'Frame1']&&!blocked(creatureAnchor(p).x,creatureAnchor(p).z,.32))")
        # Photo encounter: explicit position and heading fixture, real camera UI.
        page.evaluate("()=>{let a=creatureAnchor(BESTIARY[0]);state.x=a.x;state.z=a.z+12;state.yaw=Math.PI;state.driving=false;state.gear='camera';state.beastSeen=[];state.beastLog=[]}")
        page.keyboard.press("u")
        assert "Fotografía de campo" in page.locator("#card h1").inner_text()
        assert "El Vigía del Bosque" in page.locator("#card p").inner_text()
        assert page.evaluate("state.beastLog.includes(0)")
        page.get_by_role("button",name="Volver a la patrulla").click()
        # Amphibian light response, stationary observation.
        page.evaluate("()=>{let a=creatureAnchor(BESTIARY[1]);state.x=a.x;state.z=a.z+14;state.yaw=Math.PI;state.flashlight=true}")
        assert page.evaluate("!creaturePose(state,1).visible")
        page.evaluate("state.flashlight=false")
        page.wait_for_function("state.beastLog.includes(1)",timeout=12000)
        # EMF-only creature: hidden when other tool selected, reveal and record.
        page.evaluate("()=>{let a=creatureAnchor(BESTIARY[5]);state.x=a.x;state.z=a.z+12;state.yaw=Math.PI;state.gear='flashlight'}")
        assert page.evaluate("!creaturePose(state,5).visible")
        page.evaluate("state.gear='emf'")
        assert page.evaluate("creaturePose(state,5).visible")
        page.keyboard.press("u")
        assert page.evaluate("state.beastLog.includes(5)")
        # Observation-based approach behavior for the seam creature.
        page.evaluate("()=>{let a=creatureAnchor(BESTIARY[3]);state.x=a.x;state.z=a.z+20;state.yaw=0;state.beastMotion[3]=0}")
        page.wait_for_function("state.beastMotion[3]>.3",timeout=5000)
        page.evaluate("state.yaw=Math.PI")
        frozen=page.evaluate("state.beastMotion[3]")
        page.wait_for_timeout(600)
        assert page.evaluate("state.beastMotion[3]")==frozen
        # Titan: long-distance observation using binoculars.
        page.evaluate("()=>{let a=creatureAnchor(BESTIARY[6]);state.x=a.x;state.z=a.z+65;state.yaw=Math.PI;state.gear='binocular';state.binocular=true}")
        page.wait_for_function("state.beastLog.includes(6)",timeout=12000)
        page.screenshot(path="visual-v25-titan.png")
        page.keyboard.press("j")
        page.get_by_role("button",name="Bestiario de Blackwood").click()
        assert "DOCUMENTADO" in page.locator("#card p").inner_text()
        page.get_by_role("button",name="Volver a la patrulla").click()
        page.locator("#pause").click()
        page.reload()
        page.get_by_role("button",name="Continuar patrulla").click()
        assert page.evaluate("[0,1,5,6].every(i=>state.beastLog.includes(i))")
        mark("bestiary frames and anchors, camera, light response, EMF, approach behavior, titan observation and persistence")
        # Separate dimension: real entry, walk to artifact, portal transitions and recovery.
        assert page.evaluate("OTHER_GATES.every(g=>!blocked(g.x,g.z,.32))&&OTHER_ROOMS.every((p,i)=>!otherBlocked(i,0,10,.32)&&!otherBlocked(i,0,32,.32)&&otherBlocked(i,44,0,.32))")
        page.evaluate("()=>{let g=OTHER_GATES[0];state.x=g.x;state.z=g.z;state.yaw=0;state.driving=false;state.otherLog=[]}")
        page.keyboard.press("h")
        page.get_by_role("button",name="Cruzar el umbral").click()
        assert page.evaluate("otherActive(state)&&state.other.room===0&&state.z===-30")
        page.keyboard.down("w")
        try:
            page.wait_for_function("state.z>7",timeout=30000)
        finally:
            page.keyboard.up("w")
        page.keyboard.press("h")
        page.get_by_role("button",name="Archivar evidencia del Otro Lado").click()
        assert page.evaluate("state.otherLog.includes(0)")
        page.evaluate("state.x=0;state.z=30")
        page.keyboard.press("h")
        page.get_by_role("button",name="Atravesar la puerta").click()
        assert page.evaluate("state.other.room===1&&state.z===-30")
        page.locator("#pause").click()
        page.reload()
        page.get_by_role("button",name="Continuar patrulla").click()
        assert page.evaluate("otherActive(state)&&state.other.room===1&&state.otherLog.includes(0)")
        page.screenshot(path="visual-v27-other-side.png")
        page.locator("#pause").click()
        page.get_by_role("button",name="Regresar a Blackwood").click()
        assert page.evaluate("!otherActive(state)&&state.x===OTHER_GATES[0].x&&state.z===OTHER_GATES[0].z")
        mark("other side portal, real walking, artifact, room change, reload and emergency return")
        # Act II: valid last-classic-night fixture, then actual report buttons.
        page.evaluate("()=>{let s=fresh(13,13,Array.from({length:13},(_,i)=>({case:missions[i][0],choice:missions[i][5+missions[i][7]],verified:true})));start(s);let m=missions[13];state.x=m[2];state.z=m[3];state.driving=false}")
        page.keyboard.press("f")
        page.get_by_role("button",name=page.evaluate("missions[13][5+missions[13][7]]"),exact=True).click()
        page.get_by_role("button",name="Continuar: The Blackwood Conspiracy").click()
        assert "Noche 15" in page.locator("#card h1").inner_text()
        assert page.evaluate("CONSPIRACY.length===16&&CONSPIRACY.every(c=>{let p=storyPoint(c);return !blocked(p.x,p.z,.32)})")
        for i in range(16):
            page.get_by_role("button",name="Iniciar investigación").click()
            page.evaluate("i=>{let c=CONSPIRACY[i],p=storyPoint(c),id=c[3];state.x=p.x;state.z=p.z;state.driving=false;if(i===0)return;if(c[2]==='interior'&&!state.interiorLog.includes(id))state.interiorLog.push(id);if(c[2]==='report'){for(let k of [id*2,id*2+1])if(!state.countyEvidence.includes(k))state.countyEvidence.push(k);if(!state.countyReports.includes(id))state.countyReports.push(id)}if(c[2]==='photo')state.photoLog.push(id);if(c[2]==='audio')state.audioLog.push(id);if(c[2]==='beast')state.beastLog.push(id);if(c[2]==='loop')state.loopDone=true;if(c[2]==='links')state.linkLog=[0,1];if(c[2]==='archive')state.beastLog=[0,1,6]}",i)
            page.keyboard.press("f")
            if i==0:
                assert page.get_by_role("button",name="Remitir informe contrastado").count()==0
                page.get_by_role("button",name="Cerrar sin contrastar").click()
            else:
                page.get_by_role("button",name="Remitir informe contrastado").click()
            if i==7:
                page.get_by_role("button",name="Menú principal").click()
                page.reload()
                page.get_by_role("button",name="Continuar patrulla").click()
                assert page.evaluate("state.story.index===8 && storyScore(state)===7")
                page.evaluate("storyBrief()")
        assert "El archivo del horizonte" in page.locator("#card h1").inner_text()
        assert page.evaluate("state.story.index===16&&storyScore(state)===15&&storyValid(state.story)")
        page.screenshot(path="visual-v26-conspiracy-ending.png")
        mark("classic continuation, sixteen act-II report paths, evidence gating, persistence and ending (fixtures)")
        # Endless Night has its own persistent save and deterministic no-repeat deck.
        classic=page.evaluate("localStorage.getItem(SAVE)")
        page.get_by_role("button",name="Menú principal").click()
        page.get_by_role("button",name="Endless Night",exact=True).click()
        page.get_by_role("button",name="Nueva patrulla Endless Night").click()
        assert page.evaluate("endlessMode()&&ENDLESS_EVENTS.length===18&&ENDLESS_PLACES.filter((_,i)=>endlessPlaceOK(i)).length>=40")
        assert page.evaluate("new Set(endlessShuffle(404,0)).size===18&&JSON.stringify(endlessShuffle(404,0))===JSON.stringify(endlessShuffle(404,0))")
        page.keyboard.press("k")
        assert page.evaluate("!!state.endless.active&&state.endless.active.stage===0")
        assert page.evaluate("worldSprites(state).every(o=>o.name!=='beacon')")
        page.evaluate("()=>{let p=endlessTarget(state);state.x=p.x;state.z=p.z;state.driving=false}")
        page.keyboard.press("k")
        page.get_by_role("button",name="Registrar primera observación").click()
        assert page.evaluate("state.endless.active.stage===1")
        page.locator("#pause").click()
        page.reload()
        page.get_by_role("button",name="Endless Night",exact=True).click()
        page.get_by_role("button",name="Continuar Endless Night").click()
        assert page.evaluate("state.endless.active.stage===1")
        page.evaluate("()=>{let p=endlessTarget(state);state.x=p.x;state.z=p.z;state.driving=false}")
        page.keyboard.press("k")
        page.get_by_role("button",name="Contrastar ambas observaciones").click()
        assert page.evaluate("state.endless.total===1&&state.endless.verified===1&&!state.endless.active")
        page.keyboard.press("k")
        page.locator("#pause").click()
        page.get_by_role("button",name="Registro Endless Night").click()
        page.get_by_role("button",name="Descartar aviso actual").click()
        assert page.evaluate("state.endless.total===2&&state.endless.skipped===1")
        assert page.evaluate("localStorage.getItem(SAVE)")==classic
        page.screenshot(path="visual-v28-endless.png")
        mark("endless deck, independent save, two-stage report, reload, discard and classic isolation")
        # Rendering fixtures: checks refer to actual data used by both renderers.
        assert page.evaluate("['treeBare','treeFir','countyWindowCool','countyWindowWarm'].every(k=>ART.cells[k])")
        assert page.evaluate("NIGHT_LAMPS.every(p=>Number.isFinite(p.y)&&p.y>2)&&NIGHT_LAMPS.every(p=>{let r=roadReflection(p);return !r||wetRoadAt(r.x,r.z)})")
        assert page.evaluate("visibleForest({x:0,z:0,yaw:0},[{x:0,z:30,w:4},{x:0,z:-30,w:4}]).length===1")
        assert page.evaluate("!surfaceSceneVisible({x:768,z:384})&&surfaceSceneVisible({x:0,z:0})")
        assert page.evaluate("skyBands(240,{other:{room:0}})[0][2][2]>skyBands(240,{})[0][2][2]&&ambientZone({other:{room:2}})===9")
        page.evaluate("()=>{let p=COUNTY_INTERIORS[5];state.x=p.x;state.z=p.z+p.d/2+14;state.yaw=Math.PI;state.driving=false}")
        page.screenshot(path="visual-v29-umbral-facade.png")
        page.evaluate("()=>{state.x=0;state.z=-45;state.yaw=0;state.driving=true;state.cx=0;state.cz=-45}")
        page.screenshot(path="visual-v29-wet-road.png")
        mark("cinematic atlas, aligned lamps/reflections, forest culling, surface bounds and alternate palette")
        # Art regression: all original cells retained, new materials and panel sprites used by renderers.
        assert page.evaluate("ART.atlas.height===2048&&Object.keys(ART.cells).length===202&&new Set(Object.values(ART.cells).map(v=>v.join(','))).size===202")
        assert page.evaluate("COUNTY_INTERIORS.every(p=>countyRoomGeometry(p).some(o=>['siding','institution','wall'].includes(o.a[7]))&&!blocked(p.x,p.z+p.d/2,.32)&&!blocked(interiorEvidence(p).x,interiorEvidence(p).z,.32))")
        assert page.evaluate("COUNTY_INTERIORS.every(p=>districtInteriorArt({x:p.x,z:p.z}).length===3)")
        assert page.evaluate("OTHER_GEOMETRY.every((g,i)=>g.some(o=>o.a[7]==='runeStone')&&!otherBlocked(i,0,10,.32)&&!otherBlocked(i,0,32,.32))")
        for i in [0,2,3,5,6]:
            page.evaluate("i=>{let p=COUNTY_INTERIORS[i];state.x=p.x;state.z=p.z+p.d/2+12;state.yaw=Math.PI;state.driving=false}",i)
            page.wait_for_timeout(120)
            page.screenshot(path=f"visual-v31-facade-{i}.png")
            page.evaluate("i=>{let p=COUNTY_INTERIORS[i];state.x=p.x;state.z=p.z+p.d*.3;state.yaw=Math.PI;state.driving=false}",i)
            page.wait_for_timeout(120)
            page.screenshot(path=f"visual-v31-interior-{i}.png")
        page.evaluate("()=>{state.other={room:2,returnAt:{x:0,z:-45,yaw:0}};state.x=0;state.z=-22;state.yaw=0;state.driving=false}")
        page.wait_for_timeout(120)
        page.screenshot(path="visual-v31-ruins.png")
        mark("expanded atlas, authored wall panels, material routing, unchanged evidence and portal access")
        # Validate all eight baked phases per entity and reduced-motion selection.
        assert page.evaluate("""()=>BESTIARY.every((p,i)=>{let cells=Array.from({length:8},(_,f)=>ART.cells['beast'+i+'Frame'+f]);if(cells.some(v=>!v))return false;let ctx=ART.atlas.getContext('2d'),frames=cells.map(([x,y])=>{let b=ctx.getImageData(x*64,y*64,64,64).data;let count=0;for(let k=3;k<b.length;k+=4)if(b[k]>128)count++;return {count,key:Array.from(b).join(',')}});return frames.every(f=>f.count>200)&&new Set(frames.map(f=>f.key)).size>=4&&beastFrame(i,9,true)==='beast'+i+'Frame0'&&new Set(Array.from({length:8},(_,f)=>beastFrame(i,(f+.1)/BEAST_RATES[i],false))).size===8})""")
        page.evaluate("()=>{state.other=null;state.beastSeen=BESTIARY.map((_,i)=>i);state.driving=false;state.flashlight=false;state.gear='emf';state.binocular=false}")
        for i in range(8):
            page.evaluate("i=>{let a=creatureAnchor(BESTIARY[i]);state.x=a.x;state.z=a.z+(i===6?65:16);state.yaw=Math.PI;state.driving=false}",i)
            page.wait_for_timeout(120)
            page.screenshot(path=f"visual-v32-creature-{i}.png")
        page.keyboard.press("j")
        page.get_by_role("button",name="Bestiario de Blackwood").click()
        assert page.locator(".beastGallery canvas").count()==8
        page.screenshot(path="visual-v32-bestiary.png")
        page.get_by_role("button",name="Volver a la patrulla").click()
        mark("64 populated creature frames, anatomical animation, reduced motion and observed-creature portraits")
        # Regional artwork: deterministic sectors, bounded scenery, accessible clues.
        assert page.evaluate("BIOMES.length===9&&new Set(BIOMES.map(p=>p.ground)).size>=5&&BIOMES.every(p=>ART.cells[p.ground]&&ART.cells[p.tree]&&ART.cells[p.accent])")
        assert page.evaluate("fogDensity({x:768,z:384})>fogDensity({x:384,z:-768})")
        assert page.evaluate("""()=>{let sectors=[];for(let x=0;x<16;x++)for(let z=0;z<16;z++)sectors.push(sectorData(x,z));return sectors.every(v=>v.decor.length<=48&&v.decor.every(o=>ART.cells[o.name]&&(!o.ground?(!wetRoadAt(o.x,o.z)&&sceneryClear(o.x,o.z)):wetRoadAt(o.x,o.z))))}""")
        assert page.evaluate("COUNTY_SITES.every(p=>[0,1].every(k=>{let a=countyClue(p,k);return !blocked(a.x,a.z,.32)}))")
        assert page.evaluate("skylineSprites({x:400,z:-760,yaw:Math.PI}).some(o=>o.name==='mountainPeak')")
        assert page.evaluate("COUNTY_SITE_GEOMETRY.some(o=>o.solid&&o.a[7]==='waterDark')")
        for i in [1,2,5,7,8]:
            page.evaluate("i=>{let p=DISTRICTS[i];state.x=p.x;state.z=p.z+35;state.yaw=i===7?Math.PI:0;state.driving=true;state.cx=state.x;state.cz=state.z;state.other=null}",i)
            page.wait_for_timeout(160)
            page.screenshot(path=f"visual-v33-landscape-{i}.png")
        mark("nine regional profiles, deterministic bounded scenery, skyline and water materials, clue accessibility")
        page.keyboard.press("j")
        page.get_by_role("button",name="Atlas operativo",exact=True).click()
        assert page.locator(".fullAtlas").is_visible()
        assert page.locator("#atlasDestination option").count()==12
        page.locator("#atlasDestination").select_option("5")
        page.screenshot(path="visual-v35-atlas.png")
        page.get_by_role("button",name="Establecer rumbo").click()
        assert page.evaluate("state.countyTarget===5")
        page.keyboard.press("i")
        page.get_by_role("button",name="Inventario de evidencias").click()
        assert page.locator(".inventoryTile").count()==6
        page.screenshot(path="visual-v35-inventory.png")
        page.get_by_role("button",name="Volver a la patrulla").click()
        page.locator("#pause").click()
        page.get_by_role("button",name="Configuración de servicio").click()
        page.locator("#serviceVolume").fill("35")
        assert page.evaluate("volume===.35&&JSON.parse(localStorage.getItem(AUDIO_KEY)).volume===.35")
        page.get_by_role("button",name="Volver",exact=True).click()
        mark("operational atlas target, six inventory categories and actual persistent service settings")
        # Remaining creature record paths, actual actions from accessible position fixtures.
        # Find a clear sightline, do not bypass the record action or prefill the record.
        page.evaluate("()=>{state.other=null;state.driving=false;state.beastLog=state.beastLog.filter(i=>![2,3,4,7].includes(i));state.flashlight=false;state.binocular=false}")
        for i in [2,3,4,7]:
            page.evaluate("""i=>{let a=creatureAnchor(BESTIARY[i]);state.beastMotion[i]=0;state.gear=i===2?'recorder':i===7?'camera':'flashlight';for(let j=0;j<16;j++){let ang=j*Math.PI/8,x=a.x+Math.sin(ang)*14,z=a.z+Math.cos(ang)*14,s={...state,x,z,yaw:ang+Math.PI},o=creaturePose(s,i);if(!blocked(x,z,.32)&&roomAt(x,z)<0&&countyRoomAt(x,z)<0&&o.visible&&creatureFacing(s,o)&&creatureClear(s,o)){state.x=x;state.z=z;state.yaw=s.yaw;creatureFocus=null;return}}throw Error('No accessible observation fixture '+i)}""",i)
            if i in [2,7]:
                page.keyboard.press("u")
            if i==7:
                page.get_by_role("button",name="Descargar fotografía").wait_for()
                assert page.locator(".fieldPhoto").is_visible()
                assert page.evaluate("state.beastLog.includes(7)")
                page.get_by_role("button",name="Volver a la patrulla").click()
            else:
                page.wait_for_function("i=>state.beastLog.includes(i)",arg=i,timeout=20000)
        assert page.evaluate("[2,3,4,7].every(i=>state.beastLog.includes(i))")
        mark("remaining four creature documentation paths and current photo preview (position fixtures)")
        # All three artifacts, entering through a real gateway and transitioning by UI.
        page.evaluate("()=>{let g=OTHER_GATES[0];state.other=null;state.otherLog=[];state.x=g.x;state.z=g.z;state.driving=false}")
        page.keyboard.press("h")
        page.get_by_role("button",name="Cruzar el umbral").click()
        for i in range(3):
            assert page.evaluate("state.other.room")==i
            page.evaluate("state.x=0;state.z=8")
            page.keyboard.press("h")
            page.get_by_role("button",name="Archivar evidencia del Otro Lado").click()
            assert page.evaluate("i=>state.otherLog.includes(i)",i)
            page.evaluate("state.x=0;state.z=30")
            page.keyboard.press("h")
            if i<2:
                page.get_by_role("button",name="Atravesar la puerta").click()
            else:
                page.get_by_role("button",name="Regresar a Blackwood").click()
        assert page.evaluate("state.otherLog.length===3&&!otherActive(state)")
        mark("all three alternate-space artifact and portal UI paths (position fixtures)")
        # Ending branches, including insufficient archive despite high report count.
        assert page.evaluate("""()=>{let names=[];for(let [n,reports,beasts] of [[15,[0,1,2,3],[0,1,2]],[15,[],[]],[9,[],[]],[8,[],[]]]){let s={story:{log:Array.from({length:16},(_,i)=>({i,verified:i<n}))},countyReports:reports,beastLog:beasts};names.push(storyEnding(s)[0])}return JSON.stringify(names)===JSON.stringify(['El archivo del horizonte','La conspiración bajo reserva','La conspiración bajo reserva','El condado que se borró'])}""")
        mark("all three sequel ending rules and archive requirement")
        # Full shuffled deck: actual generation and both UI paths at prepared positions.
        page.evaluate("()=>{sessionKind='endless';start(Object.assign(fresh(),{endless:endlessState(404)}))}")
        for i in range(18):
            page.keyboard.press("k")
            page.evaluate("()=>{let p=endlessTarget(state);state.x=p.x;state.z=p.z;state.driving=false}")
            page.keyboard.press("k")
            page.get_by_role("button",name="Registrar primera observación").click()
            page.evaluate("()=>{let p=endlessTarget(state);state.x=p.x;state.z=p.z;state.driving=false}")
            page.keyboard.press("k")
            page.get_by_role("button",name="Contrastar ambas observaciones").click()
        assert page.evaluate("state.endless.total===18&&state.endless.verified===18&&new Set(state.endless.history.map(r=>r.event)).size===18&&endlessValid(state.endless)")
        page.screenshot(path="visual-v40-full-deck.png")
        mark("all eighteen Endless Night templates through both report UI stages (position fixtures)")
        # Definitive architectural details are distinct, finite, and do not alter collision.
        assert page.evaluate("""()=>{let signatures=COUNTY_INTERIORS.map(p=>{let out=[];definitiveSetDressing(p,(...a)=>out.push(a));if(out.length<5||out.some(a=>a[7]!==false||a.slice(0,6).some(v=>!Number.isFinite(v))||a.slice(3,6).some(v=>v<=0)))return '';return JSON.stringify(out)});return signatures.every(Boolean)&&new Set(signatures).size===COUNTY_INTERIORS.length&&COUNTY_INTERIORS.every(p=>!blocked(interiorDoor(p).x,interiorDoor(p).z,.32)&&!blocked(interiorEvidence(p).x,interiorEvidence(p).z,.32))}""")
        mark("definitive architecture distinct set dressing, finite geometry, passable existing doors and evidence")
        # Director unit fixtures: three distinct actions, consecutive progress, bounded log, and decline.
        assert page.evaluate("""()=>{let s=fresh();restoreDirector(s);let d=s.director;for(let i=0;i<3;i++){d.cooldown=0;if(!advanceDirector(s,1,1,1)||d.active.kind!==i)return false;let a=d.active;a.accepted=true;s.driving=i!==1;s.yaw=a.heading;let v=i===2?7:0,m=i===2?7:0;advanceDirector(s,1,m,v);advanceDirector(s,1,1,40);if(a.progress!==0)return false;for(let j=0;j<DIRECTOR_CASES[i].seconds;j++)advanceDirector(s,1,m,v);if(d.active||!d.history.at(-1).verified)return false}d.cooldown=0;advanceDirector(s,1,1,1);completeDirector(s,false);let copy=JSON.parse(JSON.stringify(s));restoreDirector(copy);return copy.director.history.length===4&&!copy.director.history.at(-1).verified&&copy.director.serial===4}""")
        page.evaluate("()=>{sessionKind='campaign';start(fresh());state.director.cooldown=0;advanceDirector(state,1,1,1);directorUI()}")
        page.get_by_role("button",name="Radio 404",exact=True).click()
        page.get_by_role("button",name="Aceptar aviso").click()
        page.wait_for_function("state.director.history.some(e=>e.kind===0&&e.verified)",timeout=20000)
        assert page.evaluate("load().director.history.some(e=>e.kind===0&&e.verified)")
        page.screenshot(path="visual-definitive-radio.png")
        mark("director three action-specific paths in fixtures and real stationary radio observation with persistent report")
        # Living County: real renderer geometry plus route and observation coordinates.
        assert page.evaluate("""()=>COUNTY_BYWAYS.length===3&&COUNTY_LANDMARKS.length===6&&BYWAY_SAMPLES.every(q=>wetRoadAt(q.x,q.z)&&!blocked(q.x,q.z,1))&&COUNTY_LANDMARKS.every(p=>!blocked(p.x,p.z,.32)&&Math.min(...BYWAY_SAMPLES.filter(q=>q.id===p.route).map(q=>dist(p.x,p.z,q.x,q.z)))<=24)""")
        assert page.evaluate("""()=>COUNTY_BYWAYS.every((r,i)=>{let q=BYWAY_SAMPLES.filter(p=>p.id===i);return q.every((v,j)=>!j||dist(v.x,v.z,q[j-1].x,q[j-1].z)<=6.0001)})""")
        mark("three connected byway paths, all route samples and six landmark positions passable")
        # Real keyboard drive along the first leg of each byway, starting from a position fixture.
        for i in range(3):
            page.evaluate("i=>{let [a,b]=COUNTY_BYWAYS[i].points;state.x=state.cx=a[0];state.z=state.cz=a[1];state.yaw=state.cyaw=Math.atan2(b[0]-a[0],b[1]-a[1]);state.driving=true;speed=0}",i)
            page.keyboard.down("w")
            try:
                page.wait_for_function("i=>dist(state.x,state.z,...COUNTY_BYWAYS[i].points[0])>20&&bywayAt(state.x,state.z)",arg=i,timeout=20000)
            finally:
                page.keyboard.up("w")
            page.screenshot(path=f"visual-dev2-byway-{i}.png")
        mark("actual keyboard driving along three secondary road segments from fixtures")
        # Use a position fixture for each discovery but require actual UI and persisted archive.
        for i in range(6):
            page.evaluate("i=>{let p=COUNTY_LANDMARKS[i];state.x=p.x;state.z=p.z;state.driving=false;tickLandmarks()}",i)
            page.keyboard.press("h")
            page.get_by_role("button",name="Archivar hallazgo").click()
            assert page.evaluate("i=>state.landmarkLog.includes(i)&&load().landmarkLog.includes(i)",i)
        page.locator("#pause").click()
        page.get_by_role("button",name="Lugares ocultos",exact=True).click()
        assert page.evaluate("state.landmarkLog.length===6")
        page.get_by_role("button",name="Volver a la patrulla").click()
        page.reload()
        page.get_by_role("button",name="Continuar patrulla").click()
        assert page.evaluate("state.landmarkSeen.length===6&&state.landmarkLog.length===6")
        page.locator("#pause").click()
        page.get_by_role("button",name="Atlas operativo",exact=True).click()
        page.screenshot(path="visual-dev2-living-atlas.png")
        page.get_by_role("button",name="Volver a la patrulla").click()
        mark("six hidden observations via actual UI at position fixtures, persistence and atlas rendering")
        # Patrol Simulation: actual input, with position fixtures for travel to the operation sites.
        page.locator("#pause").click()
        page.get_by_role("button",name="Operaciones especiales",exact=True).click()
        page.get_by_role("button",name="El coche sin matrícula",exact=True).click()
        page.get_by_role("button",name="Aceptar operación").click()
        page.evaluate("()=>{state.x=state.cx=384;state.z=state.cz=-315;state.yaw=state.cyaw=0;state.driving=true;speed=0}")
        page.wait_for_function("state.operations.active?.stage===1")
        page.keyboard.down("w")
        try:
            page.wait_for_function("state.operations.history.some(e=>e.kind===0&&e.verified)",timeout=30000)
        finally:
            page.keyboard.up("w")
        page.locator("#pause").click()
        page.get_by_role("button",name="Operaciones especiales",exact=True).click()
        page.get_by_role("button",name="Las huellas de Margaret Vale",exact=True).click()
        page.get_by_role("button",name="Aceptar operación").click()
        for i in range(3):
            page.evaluate("i=>{let p=SEARCH_CLUES[i];state.x=p.x;state.z=p.z;state.driving=false}",i)
            page.keyboard.press("h")
            page.get_by_role("button",name="Registrar testimonio" if i==2 else "Registrar pista",exact=True).click()
        assert page.evaluate("state.operations.history.some(e=>e.kind===1&&e.verified)")
        page.locator("#pause").click()
        page.get_by_role("button",name="Operaciones especiales",exact=True).click()
        page.get_by_role("button",name="La unidad que se apaga",exact=True).click()
        page.get_by_role("button",name="Aceptar operación").click()
        page.evaluate("()=>{state.x=state.cx=0;state.z=state.cz=-250;state.yaw=state.cyaw=0;state.driving=true;speed=0}")
        page.wait_for_function("state.operations.active?.stage===1")
        page.keyboard.press("e")
        page.keyboard.press("h")
        page.get_by_role("button",name="Restablecer encendido",exact=True).click()
        page.keyboard.press("e")
        page.wait_for_function("state.operations.history.some(e=>e.kind===2&&e.verified)")
        assert page.evaluate("load().operations.history.filter(e=>e.verified).length===3")
        page.screenshot(path="visual-dev3-operations.png")
        mark("three patrol operations via real input, with controlled travel positions and persistent results")
        assert not errors,errors
        browser.close()
    report["overall"]="PASS"
finally:
    (root/"qa-final-report.json").write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding="utf-8")
    server.terminate()
