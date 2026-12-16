"""Independent acceptance, Chromium. No game test hooks, no synthetic campaign progress.
Only backup/legacy cases use fixtures. Use a fresh, isolated origin and a Pages-like path.
"""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import hashlib
import json
from pathlib import Path
import shutil
import tempfile
import threading
import traceback

from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
url = "http://127.0.0.1:8796/NIGHT-PATROL-404/"
result = {"sha256_html": hashlib.sha256((root/"index.html").read_bytes()).hexdigest(),
          "environment": "Chromium headless, SwiftShader, emulated touch and Gamepad API",
          "checks": {}, "observations": {}, "errors": []}


class QuietHTTP(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def button(p, label):
    return p.get_by_role("button", name=label, exact=True)


def hold(p, key, until):
    p.keyboard.down(key)
    try:
        p.wait_for_function(until)
    finally:
        p.keyboard.up(key)


def keyboard(p):
    # All movements and decisions below originate from browser keys. Read-only predicates.
    button(p, "Nueva campaña").focus()
    p.keyboard.press("Enter")
    p.wait_for_function("mode==='play' && state.n===0 && state.driving")
    hold(p, "w", "state.z > -40")
    hold(p, "Space", "Math.abs(speed)<.25")
    p.keyboard.press("e")
    p.wait_for_function("!state.driving")
    hold(p, "w", "state.z > -19.2")
    hold(p, "d", "state.x > 4")
    assert p.evaluate("Math.hypot(state.x-6,state.z+18)<3.5")
    p.keyboard.press("f")
    p.wait_for_function("mode==='menu'")
    p.screenshot(path="visual-acceptance-diner.png")
    p.locator("#card button").first.focus()
    p.keyboard.press("Enter")
    p.wait_for_function("state.n===1 && load().n===1")
    p.reload()
    button(p, "Continuar patrulla").click()
    assert p.evaluate("state.n===1 && state.log.length===1 && state.score===1")
    result["observations"]["night1"] = p.evaluate("state.log[0]")


def mobile(p):
    button(p, "Nueva campaña").tap()
    p.wait_for_function("mode==='play'")
    p.locator("#act").tap()
    p.wait_for_function("!state.driving")
    cdp = p.context.new_cdp_session(p)
    overlaps = []
    for w,h in ((390,844), (844,390)):
        p.set_viewport_size({"width": w, "height": h})
        p.wait_for_timeout(350)
        b = p.locator('[data-key="w"]').bounding_box()
        start = p.evaluate("state.z")
        cdp.send("Input.dispatchTouchEvent", {"type":"touchStart","touchPoints":[
            {"x":b["x"]+b["width"]/2, "y":b["y"]+b["height"]/2, "id":1}]})
        try:
            p.wait_for_function("z=>state.z > z+.6", arg=start)
        finally:
            cdp.send("Input.dispatchTouchEvent", {"type":"touchEnd", "touchPoints":[]})
        p.wait_for_function("!keys.has('w')")
        for expanded in (False,True):
            if expanded:
                p.locator("#toolsToggle").tap()
            p.wait_for_timeout(250)
            p.screenshot(path=f"visual-acceptance-touch-{w}-{int(expanded)}.png")
            problems = p.evaluate("""()=>{
                const items=[...document.querySelectorAll('#touch button,#tools button,#radio')]
                  .filter(e=>e.offsetWidth&&e.offsetHeight).map(e=>[e.id||e.dataset.key,e.getBoundingClientRect()]);
                return items.flatMap(([id,a],i)=>{
                  const out=[];
                  if(a.left<-.5||a.right>innerWidth+.5||a.top<-.5||a.bottom>innerHeight+.5)out.push([id,'offscreen']);
                  for(const [name,b] of items.slice(i+1)){
                    if(Math.min(a.right,b.right)-Math.max(a.left,b.left)>2 &&
                       Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top)>2)out.push([id,name]);
                  }
                  return out;
                })
            }""")
            if problems:
                overlaps.append([w,expanded,problems])
        p.locator("#toolsToggle").tap()
    p.locator("#pause").tap()
    p.wait_for_function("mode==='menu'")
    result["observations"]["touch_overlaps"] = overlaps
    assert not overlaps, overlaps


def gamepad(p):
    p.evaluate("""()=>{
        window.qaPad={axes:[0,0,0,0],buttons:Array.from({length:17},()=>({pressed:false,value:0}))};
        Object.defineProperty(navigator,'getGamepads',{configurable:true,value:()=>[window.qaPad]})
    }""")
    def tap(i):
        p.evaluate("i=>qaPad.buttons[i]={pressed:true,value:1}", i)
        p.wait_for_function("i=>!!previousPad[i]", arg=i)
        p.evaluate("i=>qaPad.buttons[i]={pressed:false,value:0}", i)
        p.wait_for_function("i=>!previousPad[i]", arg=i)
    if not button(p,"Nueva campaña").evaluate("el=>el===document.activeElement"):
        tap(13)
    assert button(p,"Nueva campaña").evaluate("el=>el===document.activeElement")
    tap(0)
    p.wait_for_function("mode==='play' && state.driving")
    p.evaluate("qaPad.axes[1]=-.85")
    p.wait_for_function("state.z > -43")
    p.evaluate("qaPad.axes[1]=0")
    tap(1)
    p.wait_for_function("Math.abs(speed)<.4")
    tap(0)
    assert p.evaluate("!state.driving")
    tap(9)
    p.wait_for_function("mode==='menu' && document.body.dataset.screen==='pause'")


def offline(p):
    p.wait_for_function("navigator.serviceWorker.controller!==null")
    assert p.evaluate("navigator.serviceWorker.controller.scriptURL") == url+"sw.js"
    button(p, "Nueva campaña").click()
    p.keyboard.press("e")
    p.wait_for_function("!state.driving && !load().driving")
    p.context.set_offline(True)
    try:
        p.goto(url+"?offline=1")
        button(p, "Continuar patrulla").click()
        assert p.evaluate("mode==='play' && !state.driving && state.x>0")
        assert p.evaluate("""async()=>{const r=await fetch('./manifest.webmanifest');
          const m=await r.json(); const icon=await fetch(m.icons[0].src);
          return r.ok && icon.ok && new URL(m.start_url,location.href).href===new URL('./',location.href).href}""")
    finally:
        p.context.set_offline(False)


def recovery(p):
    button(p, "Nueva campaña").click()
    p.keyboard.press("e")
    p.keyboard.press("p")
    button(p, "Menú principal").click()
    button(p, "Copias de seguridad").click()
    with p.expect_download() as download:
        button(p,"Exportar campaña").click()
    original = Path(download.value.path()).read_bytes()
    expected = json.loads(original)["campaign"]
    def upload(data):
        p.locator("#backupInput").set_input_files({"name":"qa.json","mimeType":"application/json","buffer":data})
    def title(name):
        p.get_by_text(name,exact=True).wait_for()
    button(p,"Volver").click()
    for data in (b'{', b'0'*262145, original.replace(b'"version": 1',b'"version": -1')):
        upload(data)
        title("Copia rechazada")
        assert p.evaluate("load()")==expected
        button(p,"Volver").click()
    p.evaluate("localStorage.setItem(SAVE, '{')")
    p.reload()
    button(p, "Copias de seguridad").click()
    upload(original)
    title("Confirmar restauración")
    button(p,"Restaurar campaña").click()
    title("Campaña restaurada")
    assert p.evaluate("load()")==expected
    p.reload()
    button(p,"Continuar patrulla").click()
    assert p.evaluate("!state.driving && state.x>0")


def quota(p):
    button(p,"Nueva campaña").click()
    p.keyboard.press("p")
    previous = p.evaluate("localStorage.getItem(SAVE)")
    p.evaluate("""()=>{const write=Storage.prototype.setItem;
      Storage.prototype.setItem=function(k,v){
        if(k===SAVE)throw new DOMException('QA','QuotaExceededError');return write.call(this,k,v)}}""")
    button(p,"Volver a la patrulla").click()
    p.keyboard.press("e")
    p.locator("#saveWarning").wait_for(state="visible")
    assert p.evaluate("localStorage.getItem(SAVE)")==previous
    p.reload()
    button(p,"Continuar patrulla").click()
    assert p.evaluate("state.driving && saveProblem===false")


def legacy(p):
    # In pre-partition saves a pedestrian can stand where a wall exists now.
    checks=p.evaluate("""()=>WING_ROOMS.map(r=>{
      const s=fresh(),b=COUNTY_INTERIORS[r.building];
      Object.assign(s,{driving:false,x:r.doorX,z:b.z-b.d*.3});
      if(!blocked(s.x,s.z,.32))return {id:r.id,obstacle:false};
      try{
        const t=parseBackup(backupText(s));return {id:r.id,obstacle:true,
          recovered:!blocked(t.x,t.z,.32)&&countyRoomAt(t.x,t.z)===r.building&&!t.driving};
      }catch(e){return {id:r.id,obstacle:true,error:e.message}}
    })""")
    result["observations"]["legacy"]=checks
    assert sum(c["obstacle"] for c in checks)>=6
    assert all(c.get("recovered") for c in checks if c["obstacle"]),checks


with tempfile.TemporaryDirectory() as dest, sync_playwright() as pw:
    game=Path(dest)/"NIGHT-PATROL-404"
    game.mkdir()
    for name in ("index.html","sw.js","manifest.webmanifest","icon.svg","icon-192.png","icon-512.png"):
        shutil.copyfile(root/name,game/name)
    server=ThreadingHTTPServer(("127.0.0.1",8796),partial(QuietHTTP,directory=dest))
    threading.Thread(target=server.serve_forever,daemon=True).start()
    try:
        browser=pw.chromium.launch(args=["--enable-unsafe-swiftshader","--use-gl=angle","--use-angle=swiftshader"])
        result["browser"]=browser.version
        for test in (keyboard, mobile, gamepad, offline, recovery, quota, legacy):
            opts={"viewport":{"width":1100,"height":700}}
            if test==mobile:
                opts.update(viewport={"width":390,"height":844},is_mobile=True,has_touch=True)
            ctx=browser.new_context(**opts)
            p=ctx.new_page()
            p.set_default_timeout(22000)
            errors=[]
            p.on("pageerror",lambda e: errors.append(str(e)))
            try:
                p.goto(url)
                test(p)
                assert not errors,errors
                result["checks"][test.__name__]="VERIFICADO"
            except Exception:
                result["checks"][test.__name__]="FALLIDO"
                result["errors"].append([test.__name__,traceback.format_exc(),errors])
                print(traceback.format_exc(),flush=True)
            finally:
                print(test.__name__,result["checks"][test.__name__],flush=True)
                ctx.close()
        browser.close()
    finally:
        server.shutdown()
        server.server_close()
        (root/"qa-acceptance-report.json").write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8")
assert not result["errors"],result["errors"]
