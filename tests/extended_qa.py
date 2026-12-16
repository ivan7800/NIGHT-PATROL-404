"""Extended repeatable software-renderer stability benchmark.
Position fixtures between phases; actual keyboard controls during each drive.
Not a physical-device test or complete campaign playthrough.
"""
import json, os, sys, time, subprocess, urllib.request, statistics
from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
duration = int(os.environ.get("NP404_SOAK_SECONDS", "120"))
if duration not in (120, 600, 7200):
    raise ValueError("NP404_SOAK_SECONDS must be 120, 600 or 7200")
url = "http://127.0.0.1:8768/"
report = {"environment":"CI Chromium SwiftShader; explicit position fixtures", "requested_seconds":duration, "overall":"FAIL", "phases":[], "errors":[], "gates":{"p95_ms_max":66.7,"minimum_fps_samples_per_second":10,"sector_cache_max":36,"active_sectors_max":9}}
server = subprocess.Popen([sys.executable,"-m","http.server","8768","--bind","127.0.0.1"],cwd=root)
def percentile(values, q):
    v=sorted(values)
    return round(v[min(len(v)-1,int((len(v)-1)*q))],2)
try:
    for _ in range(60):
        try:
            urllib.request.urlopen(url,timeout=1).close()
            break
        except OSError:
            time.sleep(.2)
    else:
        raise RuntimeError("HTTP startup failed")
    with sync_playwright() as pw:
        browser=pw.chromium.launch(headless=True,args=["--enable-unsafe-swiftshader","--use-gl=angle","--use-angle=swiftshader"])
        p=browser.new_page(viewport={"width":1000,"height":650},reduced_motion="reduce")
        p.on("pageerror",lambda e:report["errors"].append(str(e)))
        p.goto(url)
        p.get_by_role("button",name="Nueva campaña").click()
        p.wait_for_function("mode==='play'")
        p.evaluate("setQuality('low')")
        # 9 regional fixtures + a realm fixture. Every phase is sampled separately.
        # The 2-hour run cycles all ten phases at most once per minute.
        count=max(10,duration//60)
        chunk=duration/count
        wall=time.monotonic()
        slow_phases=[]
        for index in range(count):
            zone=index%10
            fixture=p.evaluate("""i=>{state.other=null;state.loopActive=false;state.cosmic.active=null;state.operations.active=null;state.director.active=null;let d=DISTRICTS[i%9];let x=d.x,z=d.z+35;if(i===9){state.other={room:1,returnAt:{x:0,z:-45,yaw:0}};x=0;z=-22;}else if(blocked(x,z,1)){x=d.x+35;z=d.z;}if(i!==9&&blocked(x,z,1))throw Error('blocked benchmark fixture '+i);state.x=state.cx=x;state.z=state.cz=z;state.yaw=state.cyaw=0;state.driving=i!==9;speed=0;return {x,z,zone:i===9?'Other Side':d.name}}""",zone)
            p.evaluate("""()=>{window.__soakFrames=[];window.__soakStart=performance.now();window.__soakLast=performance.now();window.__soakCounters={...PERF};window.__soakActive=true;function f(t){if(!window.__soakActive)return;window.__soakFrames.push(t-window.__soakLast);window.__soakLast=t;requestAnimationFrame(f)}requestAnimationFrame(f)}""")
            p.keyboard.down("w")
            try:
                p.wait_for_timeout(min(2000,chunk*250))
            finally:
                p.keyboard.up("w")
            p.keyboard.down(" ")
            try:
                p.wait_for_timeout(1000)
            finally:
                p.keyboard.up(" ")
            p.wait_for_timeout(max(0,chunk*1000-min(2000,chunk*250)-1000))
            stats=p.evaluate("""()=>{window.__soakActive=false;return {ms:performance.now()-window.__soakStart,frames:window.__soakFrames.slice(1),cache:sectorCache.size,active:activeSectors.length,atlas:Object.keys(ART.cells).length,finite:[state.x,state.z,state.yaw,state.sanity].every(Number.isFinite),heap:performance.memory?.usedJSHeapSize??null,x:state.x,z:state.z,rendered:PERF.worldRenders-window.__soakCounters.worldRenders}}""")
            values=stats.pop("frames")
            if not values:
                raise RuntimeError("No frame samples")
            entry={**fixture,**stats,"samples":len(values),"median_ms":round(statistics.median(values),2),"p95_ms":percentile(values,.95),"p99_ms":percentile(values,.99)}
            report["phases"].append(entry)
            print("EXTENDED PHASE",json.dumps(entry),flush=True)
            assert stats["finite"] and stats["cache"]<=36 and stats["active"]<=9 and stats["atlas"]==254
            if (min(stats["rendered"],len(values)) < stats["ms"]/1000*10
                    or entry["p95_ms"] > report["gates"]["p95_ms_max"]):
                slow_phases.append(index)
            assert not report["errors"],report["errors"]
            if index<10:
                p.screenshot(path=f"visual-dev7-soak-{index}.png")
        report["elapsed_seconds"]=round(time.monotonic()-wall,2)
        assert report["elapsed_seconds"]>=duration
        p.evaluate("()=>{state.other=null;state.x=state.cx=0;state.z=state.cz=-45;state.driving=true;save()}")
        p.reload()
        p.get_by_role("button",name="Continuar patrulla").click()
        assert p.evaluate("state.n===0 && validCampaign(load())")
        assert not report["errors"],report["errors"]
        report["slow_phases"]=slow_phases
        assert not slow_phases, slow_phases
        report["overall"]="PASS"
        browser.close()
finally:
    (root/"qa-extended-report.json").write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding="utf-8")
    server.terminate()
    server.wait(timeout=10)
