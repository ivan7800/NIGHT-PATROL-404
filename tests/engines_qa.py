"""Cross-engine smoke test on Linux. No direct writes into the game."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
from threading import Thread
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
url = "http://127.0.0.1:8798/"
report = {}
with ThreadingHTTPServer(("127.0.0.1",8798),partial(SimpleHTTPRequestHandler,directory=root)) as http, sync_playwright() as pw:
    Thread(target=http.serve_forever,daemon=True).start()
    try:
        for engine in (pw.firefox,pw.webkit):
            r = report[engine.name] = {"status":"FALLIDO","errors":[]}
            try:
                with engine.launch() as browser:
                    r["version"]=browser.version
                    page=browser.new_page(viewport={"width":1280,"height":720})
                    page.set_default_timeout(25000)
                    page.on("pageerror",lambda e:r["errors"].append(str(e)))
                    page.goto(url)
                    def click(name):
                        page.get_by_role("button", name=name, exact=True).click()
                    click("Nueva campaña")
                    page.wait_for_function("mode==='play' && state.driving")
                    r["renderer"]=page.locator("body").get_attribute("data-renderer")
                    page.keyboard.down("w")
                    try:
                        page.wait_for_function("state.z > -43")
                    finally:
                        page.keyboard.up("w")
                    page.keyboard.down("Space")
                    try:
                        page.wait_for_function("Math.abs(speed)<.3")
                    finally:
                        page.keyboard.up("Space")
                    page.keyboard.press("e")
                    page.wait_for_function("!state.driving && !load().driving")
                    page.keyboard.press("p")
                    click("Configuración de servicio")
                    page.locator("#brightness").fill("110")
                    page.reload()
                    click("Continuar patrulla")
                    page.wait_for_function("mode==='play' && !state.driving && state.z>-43 && brightness===110")
                    page.screenshot(path=f"visual-engine-{engine.name}.png")
                    assert not r["errors"],r["errors"]
                    r["status"]="VERIFICADO"
            except Exception as exc:
                r["errors"].append(str(exc))
            print(engine.name,r,flush=True)
    finally:
        http.shutdown()
        (root/"qa-engines-report.json").write_text(json.dumps(report,indent=2))
assert len(report)==2 and all(r["status"]=="VERIFICADO" for r in report.values()),report
