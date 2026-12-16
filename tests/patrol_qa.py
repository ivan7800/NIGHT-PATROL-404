"""Position fixtures + live audio, UI, elapsed aiming and keyboard-led escort."""
import functools
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
handler = functools.partial(SimpleHTTPRequestHandler, directory=root)
with ThreadingHTTPServer(("127.0.0.1",8795),handler) as server, sync_playwright() as pw:
    Thread(target=server.serve_forever, daemon=True).start()
    browser = pw.chromium.launch(args=["--enable-unsafe-swiftshader","--use-gl=angle","--use-angle=swiftshader"])
    page = browser.new_page(viewport={"width":1000,"height":650})
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto("http://127.0.0.1:8795/")
    def click(name):
        page.get_by_role("button", name=name, exact=True).click()
    click("Nueva campaña")
    page.evaluate("setQuality('low')")
    page.wait_for_function("mix && audio.state==='running'")
    assert page.evaluate("""()=>{
      const a={x:0,z:-45},b={x:105,z:104},dry=driveStep(a,0,1,1,false,.05,false),wet=driveStep(a,0,1,1,false,.05,true);
      if(roadCondition(a.x,a.z)!=='paved'||roadCondition(b.x,b.z)!=='field'||dry.speed<=wet.speed||dry.yaw<=wet.yaw)return false;
      if(driveStep(a,10,0,0,true,.05,true).speed<=driveStep(a,10,0,0,true,.05,false).speed)return false;
      if(driveStep(b,8,1,1,false,.05,false).speed>8||driveStep(a,-4,-1,1,false,.05,false).yaw>=0)return false;
      if(!COUNTY_BYWAYS.every(b=>roadCondition(...b.points[0])==='gravel'))return false;
      if(!RELAY.every(p=>!blocked(p.x,p.z,.32)))return false;
      for(let z=RELAY[2].z;z<RELAY[3].z;z+=.1)if(blocked(RELAY[2].x,z,.32))return false;
      const s={};startOperation(s,3);s.operations.active.stage=4;restoreOperations(s);
      if(s.operations.active)return false;
      startOperation(s,3);s.operations.active.remaining=.1;
      return advanceOperation(s,.2,0,0)==='expired'&&!s.operations.history.at(-1).verified
    }""")
    page.keyboard.down("w")
    page.wait_for_function("speed>8")
    page.keyboard.up("w")
    page.keyboard.down(" ")
    page.wait_for_function("speed===0")
    page.keyboard.up(" ")
    page.keyboard.press("l")
    peak=page.evaluate("""async()=>{
     const analyser=audio.createAnalyser();analyser.fftSize=2048;mix.limiter.connect(analyser);
     const buf=new Float32Array(analyser.fftSize);let max=0;setVolume(100);
     for(let i=0;i<30;i++){await new Promise(r=>setTimeout(r,35));analyser.getFloatTimeDomainData(buf);
       for(const v of buf)max=Math.max(max,Math.abs(v))}
     mix.limiter.disconnect(analyser);return max
    }""")
    assert .001 < peak < 1, peak
    print("VERIFICADO: drive, surfaces, braking, recovery route, expiry. Sample peak under rain + siren", peak, flush=True)
    page.keyboard.press("l")
    page.keyboard.press("p")
    click("Configuración de servicio")
    for key, value in [("world","45"),("score","25"),("vehicle","0"),("dispatch","80")]:
        page.locator("#mix-"+key).fill(value)
    page.wait_for_function("mix.buses.vehicle.every(v=>v.gain.value<.002)&&mix.buses.world.every(v=>Math.abs(v.gain.value-.45)<.01)")
    page.reload()
    click("Continuar patrulla")
    assert page.evaluate("faders.world===.45&&faders.score===.25&&faders.vehicle===0&&faders.dispatch===.8")
    page.keyboard.press("p")
    click("Operaciones especiales")
    click("La voz del kilómetro cero")
    click("Aceptar operación")
    page.evaluate("()=>{state.driving=false;Object.assign(state,RELAY[0]);state.yaw=0}")
    page.wait_for_function("mix.carrier.gain.gain.value>.008")
    assert page.evaluate("state.operations.active.progress===0")
    page.keyboard.down("ArrowLeft")
    try:
        page.wait_for_function("receiver(state,state.operations.active).lock")
    finally:
        page.keyboard.up("ArrowLeft")
    page.wait_for_function("state.operations.active.stage===1",timeout=60000)
    page.evaluate("()=>{Object.assign(state,RELAY[1]);state.yaw=Math.PI}")
    page.wait_for_function("state.operations.active.progress>1")
    page.screenshot(path=str(root/"visual-relay.png"))
    page.wait_for_function("state.operations.active.stage===2")
    page.evaluate("()=>{Object.assign(state,RELAY[2]);state.yaw=0}")
    page.keyboard.press("h")
    click("Acompañar a Elsie")
    page.evaluate("()=>{state.z+=9}")
    page.wait_for_timeout(350)
    assert page.evaluate("state.operations.active.progress===0")
    page.evaluate("()=>{state.z-=9}")
    page.keyboard.down("w")
    try:
        page.wait_for_function("state.operations.active.progress>4")
        assert page.evaluate("parseBackup(backupText(state)).operations.active.progress>4")
        page.wait_for_function("state.z>=RELAY[3].z-.3")
    finally:
        page.keyboard.up("w")
    page.wait_for_function("!state.operations.active")
    assert page.evaluate("load().operations.history.some(e=>e.kind===3&&e.verified)")
    assert not errors, errors
    print("VERIFICADO: mixer, reload, live signal lock, rescue, separation, escort and saved result")
    browser.close()
    server.shutdown()
