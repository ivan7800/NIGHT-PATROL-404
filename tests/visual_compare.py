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
            p.get_by_role("button",name="Nueva campaña").click()
            p.evaluate("() => {muted=true;state.worldTime=0;state.x=0;state.z=-45;state.yaw=0;state.driving=true}")
            p.wait_for_timeout(350)
            p.screenshot(path=str(root/f"visual-{label}-comparison-road.png"))
            p.evaluate("() => {state.x=1;state.z=-22;state.yaw=1.57;state.driving=false;state.worldTime=0}")
            p.wait_for_timeout(350)
            p.screenshot(path=str(root/f"visual-{label}-comparison-diner.png"))
            p.close()
        browser.close()
