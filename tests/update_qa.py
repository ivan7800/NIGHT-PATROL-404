"""Upgrade an actual main or DEV11 installation under the Pages subdirectory.
No synthetic saves or cache edits. The old game creates the saved patrol.
"""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import hashlib, json, os, shutil, subprocess, tempfile
from pathlib import Path
from threading import Thread
from playwright.sync_api import sync_playwright

root=Path(__file__).resolve().parents[1]
url="http://127.0.0.1:8801/NIGHT-PATROL-404/"
files=("index.html","manifest.webmanifest","icon.svg","sw.js")
origins=["c71f79fb158c6ae3d9013346c8d16e3f82a89a53","c8a6058db78a64dfaefebe540f81ba8a6b4126b6"]
report={}
with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
    folder=Path(tmp)/"NIGHT-PATROL-404"
    folder.mkdir()
    with ThreadingHTTPServer(("127.0.0.1",8801),partial(SimpleHTTPRequestHandler,directory=tmp)) as http:
        Thread(target=http.serve_forever,daemon=True).start()
        browser=pw.chromium.launch(args=["--enable-unsafe-swiftshader","--use-gl=angle","--use-angle=swiftshader"])
        try:
            for ref in origins:
                r=report[ref]=dict(status="FALLIDO",errors=[])
                # SimpleHTTPRequestHandler uses second-resolution If-Modified-Since.
                # Preserve the historical timestamp so a fast copy of the newer
                # worker cannot be misreported as an unchanged 304 response.
                historical=int(subprocess.check_output(["git","show","-s","--format=%ct",ref],cwd=root))
                for name in files:
                    (folder/name).write_bytes(subprocess.check_output(["git","show",ref+":"+name],cwd=root))
                    os.utime(folder/name,(historical,historical))
                with browser.new_context(viewport={"width":1100,"height":700}) as ctx:
                    p=ctx.new_page()
                    p.on("pageerror",lambda e:r["errors"].append(str(e)))
                    p.goto(url)
                    p.wait_for_function("navigator.serviceWorker.controller!==null")
                    r["old"]=p.evaluate("caches.keys()")
                    p.get_by_role("button",name="Nueva campaña",exact=True).click()
                    p.keyboard.press("e")
                    p.wait_for_function("!state.driving && !load().driving")
                    prior=p.evaluate("()=>[state.x,state.z,state.n,state.driving]")
                    p.keyboard.press("p")
                    for name in (*files,"icon-192.png","icon-512.png"):
                        shutil.copyfile(root/name,folder/name)
                    # Explicitly ask for an update. Check that the *new* worker took over.
                    p.evaluate("""async()=>{const reg=await navigator.serviceWorker.ready;
                        const changed=new Promise(resolve=>navigator.serviceWorker.addEventListener(
                          'controllerchange',()=>resolve(true),{once:true}));
                        await reg.update();
                        if(!await Promise.race([changed,new Promise(r=>setTimeout(()=>r(false),20000))]))
                          throw Error('New worker did not claim the existing tab')
                    }""")
                    # controllerchange may precede completion of activate.waitUntil.
                    # Require the new worker to finish within a bounded interval
                    # and then assert cleanup; do not delete any cache from the test.
                    r["at_controllerchange"]=p.evaluate("caches.keys()")
                    p.wait_for_function("navigator.serviceWorker.controller?.state==='activated'",timeout=10000)
                    r["new"]=p.evaluate("caches.keys()")
                    assert len(r["new"])==1 and not set(r["old"]).intersection(r["new"]),r
                    ctx.set_offline(True)
                    p.goto(url+"?upgraded=1")
                    p.get_by_role("button",name="Continuar patrulla",exact=True).click()
                    assert p.evaluate("()=>[state.x,state.z,state.n,state.driving]")==prior
                    assert p.evaluate("Object.keys(ART.cells).length===254")
                    # All cached files must match the candidate byte-for-byte, also offline.
                    for name in ("index.html","manifest.webmanifest","icon.svg","icon-192.png","icon-512.png"):
                        sha=p.evaluate("""async name=>{const r=await fetch('./'+name);
                          return [...new Uint8Array(await crypto.subtle.digest('SHA-256',await r.arrayBuffer()))]
                            .map(v=>v.toString(16).padStart(2,'0')).join('')}""",name)
                        assert sha==hashlib.sha256((root/name).read_bytes()).hexdigest(),name
                    r["position"]=prior
                    # Pointer lock requires a real click and can be denied by the browser.
                    p.mouse.click(550,350)
                    p.wait_for_timeout(300)
                    if p.evaluate("document.pointerLockElement===canvas"):
                        before=p.evaluate("state.yaw")
                        p.mouse.move(640,350,steps=6)
                        p.wait_for_function("previous=>Math.abs(state.yaw-previous)>.001",arg=before,timeout=5000)
                        r["mouse"]="VERIFICADO"
                    else:
                        r["mouse"]="BLOQUEADO"
                    p.keyboard.press("p")
                    p.keyboard.press("Tab")
                    assert p.evaluate("document.activeElement?.textContent==='Volver a la patrulla'")
                    p.keyboard.press("Enter")
                    p.wait_for_function("mode==='play'")
                    r["tab"]="VERIFICADO"
                    assert not r["errors"],r
                    r["status"]="VERIFICADO"
                    print(ref,r,flush=True)
        finally:
            (root/"qa-upgrade-report.json").write_text(json.dumps(report,indent=2))
            browser.close()
            http.shutdown()
