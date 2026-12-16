"""Act fixtures and browser UI tests, not a played campaign or visual approval."""
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
server = ThreadingHTTPServer(("127.0.0.1",8794),partial(SimpleHTTPRequestHandler,directory=str(root)))
Thread(target=server.serve_forever,daemon=True).start()
try:
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width":1000,"height":800})
        errors = []
        page.on("pageerror",lambda e: errors.append(str(e)))
        page.goto("http://127.0.0.1:8794/")
        def click(label):
            page.get_by_role("button",name=label,exact=True).click(timeout=5000)
        click("Nueva campaña")
        assert page.evaluate("""() => {
          if(FIELD_TAPE.length!==30||new Set(FIELD_TAPE).size!==30||TAPE_ECHO.length!==16)return false;
          const make=verified=>({log:Array.from({length:13},()=>({verified})),story:{
            finalReport:{verified},log:Array.from({length:16},()=>({verified}))}});
          return TAPE_ECHO.every(([i],j)=>i>=0&&i<14+j&&tapeEntry(make(true),14+j)!==tapeEntry(make(false),14+j))
        }""")
        page.evaluate("""() => {
          const s=fresh(13,0,Array.from({length:13},()=>({case:'Sin datos',choice:'Reserva',verified:false})));
          s.story={index:14,classicScore:0,log:Array.from({length:14},(_,i)=>({i,verified:false})),carbons:[-1,0,0,'2',999]};
          start(s)
        }""")
        assert page.evaluate("!carbonLog(state).length&&!storyReady(state,CONSPIRACY[14])")
        page.evaluate("state.interiorLog=[0,5,3,4,2,6]")
        page.keyboard.press("j")
        click("Cintas personales")
        for i in range(28,-1,-1):
            assert page.evaluate("i=>document.querySelector('#card p').textContent.includes(FIELD_TAPE[i])",i)
            if i:
                page.evaluate("Array.from(document.querySelectorAll('#card button')).find(b=>b.textContent==='Toma anterior').click()")
        click("Volver a la libreta")
        click("Mesa de conexiones")
        click("Papel carbón")
        def room(i):
            return page.evaluate("i=>COUNTY_INTERIORS[i].name",i)
        for i,correct in enumerate([5,4,6]):
            click("Cotejar · "+page.evaluate("i=>CARBONS[i][2]",i))
            if i==0:
                click(room(4))
                assert page.evaluate("!carbonLog(state).length")
                click("Volver al cotejo")
            click(room(correct))
            assert page.evaluate("carbonLog(load()).length")==i+1
            assert page.evaluate("storyReady(state,CONSPIRACY[14])")==bool(i)
        page.reload()
        click("Continuar patrulla")
        assert page.evaluate("!state.linkLog.length&&carbonLog(state).length===3&&storyReady(state,CONSPIRACY[14])")
        page.evaluate("""()=>{let p=storyPoint(CONSPIRACY[14]);state.driving=false;state.x=p.x;state.z=p.z}""")
        page.keyboard.press("f")
        click("Remitir informe contrastado")
        assert page.evaluate("state.story.index===15&&state.story.log[14].verified")
        images=set()
        for i in range(8):
            page.evaluate("""i=>{
                if(i<5){
                    let [score,n]=[[14,7],[14,0],[8,0],[5,0],[0,0]][i];
                    state.story.classicScore=score;
                    state.anomalyLog=Array.from({length:n},(_,j)=>j);
                    classicConclusion(state)
                }else{
                    state.story.index=16;
                    state.story.log=Array.from({length:16},(_,j)=>({i:j,verified:j<[16,9,0][i-5]}));
                    state.countyReports=[0,1,2,3];state.beastLog=[1,2,3];
                    storyFinish(state)
                }
            }""",i)
            assert page.evaluate("""i=>document.getElementById('dialogTitle').textContent===LAST_PRINTS[i][0]&&
                document.getElementById('lastPrint').getAttribute('aria-label')===LAST_PRINTS[i][2]""",i)
            images.add(page.locator("#lastPrint").evaluate("c=>c.toDataURL()"))
            page.screenshot(path=str(root/f"visual-ending-{i}.png"))
        assert len(images)==8 and not errors,errors
        browser.close()
        print("VERIFICADO · 30 entradas, 16 bifurcaciones, 3 cotejos, persistencia, noche 29 sin avisos y 8 láminas distintas. Estados preparados.")
finally:
    server.shutdown()
    server.server_close()
