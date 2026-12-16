"""Actual settings and scripted county views. Pose fixtures are used only for the views."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
import json
root = Path(__file__).resolve().parents[1]
errors=[]
with ThreadingHTTPServer(('127.0.0.1',8797),partial(SimpleHTTPRequestHandler,directory=root)) as http, sync_playwright() as pw:
    Thread(target=http.serve_forever,daemon=True).start()
    try:
        browser=pw.chromium.launch(args=['--enable-unsafe-swiftshader','--use-gl=angle','--use-angle=swiftshader'])
        p=browser.new_page(viewport={'width':1366,'height':768},reduced_motion='no-preference')
        p.on('pageerror',lambda e: errors.append(str(e)))
        p.goto('http://127.0.0.1:8797/')
        def click(label):
            p.get_by_role('button',name=label,exact=True).click(timeout=8000)
        p.screenshot(path='visual-title.png')
        timing=p.evaluate("()=>performance.getEntriesByType('navigation')[0].toJSON()")
        click('Configuración de servicio')
        p.locator('#brightness').fill('120')
        p.locator('#steady').check()
        p.locator('#still').check()
        p.reload()
        assert p.evaluate("brightness===120&&canvas.style.filter==='brightness(120%)'&&reduceFlashes&&REDUCE_MOTION.matches")
        click('Configuración de servicio')
        p.locator('#steady').uncheck()
        p.locator('#still').uncheck()
        p.locator('#brightness').fill('100')
        p.keyboard.press('Escape')
        click('Nueva campaña')
        assert p.evaluate("!REDUCE_MOTION.matches&&!reduceFlashes&&brightness===100")
        assert p.evaluate("Object.keys(ART.cells).length===256&&Object.values(ART.cells).every(([x,y])=>x>=0&&x<8&&y>=0&&y<32)")
        for i in range(9):
            p.evaluate('i=>{let d=DISTRICTS[i];state.x=state.cx=d.x;state.z=state.cz=d.z+(i?35:-45);state.yaw=state.cyaw=0;speed=0}',i)
            p.wait_for_timeout(360)
            p.screenshot(path=f'visual-county-{i}.png')
        rules=p.evaluate((root/"tests/rules_qa.js").read_text(encoding="utf-8"))
        assert rules["combinations"]==507904 and rules["recovered"]==18,rules
        props=p.evaluate("DISTRICT_PROPS.filter(o=>/^countySilhouette[0-8]$/.test(o.name)).map(o=>o.district)")
        assert len(set(props))==9,props
        shoulders=p.evaluate("""()=>DISTRICTS.map((d,i)=>DISTRICT_PROPS.filter(o=>o.district===i
            &&!/^countySilhouette[0-8]$/.test(o.name)).map(o=>o.name).sort())""")
        assert len({tuple(row) for row in shoulders})==9
        assert [i for i,row in enumerate(shoulders) if 'countySilhouette9' in row]==[0,8]
        assert not errors,errors
        (root/'qa-display-report.json').write_text(json.dumps(dict(rules=rules,shoulders=shoulders,districts=props,load_ms=timing['loadEventEnd'],renderer=p.locator('body').get_attribute('data-renderer'),browser=browser.version,errors=errors),indent=2))
        browser.close()
    finally:
        http.shutdown()
