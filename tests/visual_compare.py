"""Capture the same two views in the immutable 0.8 base and this candidate."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import subprocess, tempfile
root=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as d:
    before=Path(d)/"before.html"
    before.write_bytes(subprocess.check_output(["git","show","622f66aeb9ed90595aaabab39f91a44f68af481e:index.html"],cwd=root))
    with sync_playwright() as pw:
        browser=pw.chromium.launch(headless=True,args=["--enable-unsafe-swiftshader","--use-gl=angle","--use-angle=swiftshader"])
        for label,file in [("before",before),("after",root/"index.html")]:
            p=browser.new_page(viewport={"width":1000,"height":650},reduced_motion="reduce")
            p.goto(file.as_uri())
            p.wait_for_timeout(250)
            p.screenshot(path=str(root/f"visual-{label}-main-menu.png"))
            p.get_by_role("button",name="Nueva campaña").click()
            p.evaluate("() => {muted=true;state.worldTime=0;state.x=0;state.z=-45;state.yaw=0;state.driving=true}")
            p.wait_for_timeout(350)
            p.screenshot(path=str(root/f"visual-{label}-comparison-road.png"))
            p.evaluate("() => {state.x=1;state.z=-22;state.yaw=1.57;state.driving=false;state.worldTime=0}")
            p.wait_for_timeout(350)
            p.screenshot(path=str(root/f"visual-{label}-comparison-diner.png"))
            for name,x,z,yaw in [("front",0,-37,3.14159265),("quarter",-6,-39,2.35619449),("side",6,-45,-1.57079633)]:
                p.evaluate("a=>{state.x=a[0];state.z=a[1];state.yaw=a[2];state.driving=false;state.cx=0;state.cz=-45;state.cyaw=0}",[x,z,yaw])
                p.wait_for_timeout(250)
                p.screenshot(path=str(root/f"visual-{label}-comparison-car-{name}.png"))
            for i in range(6):
                p.evaluate("""i=>{let [x,z,w,d]=buildings[i],[nx,nz]=roomInfo[i].door,dep=(nx?w:d)/2;state.driving=false;state.x=x+nx*(dep+5);state.z=z+nz*(dep+5);state.yaw=Math.atan2(-nx,-nz)}""",i)
                p.wait_for_timeout(200)
                p.screenshot(path=str(root/f"visual-{label}-location-{i+1}-exterior.png"))
                p.evaluate("""i=>{let [x,z]=buildings[i],[nx,nz]=roomInfo[i].door;state.x=x+nx*1.1;state.z=z+nz*1.1;state.yaw=Math.atan2(-nx,-nz)}""",i)
                p.wait_for_timeout(200)
                p.screenshot(path=str(root/f"visual-{label}-location-{i+1}-interior.png"))
            for i in range(6):
                p.evaluate("""i=>{state.n=i;let a=anomalies[i];state.driving=false;state.x=a.x;state.z=a.z-7;state.yaw=0;state.worldTime=0}""",i)
                p.wait_for_timeout(200)
                p.screenshot(path=str(root/f"visual-{label}-anomaly-{i+1}.png"))
            p.close()
        browser.close()
