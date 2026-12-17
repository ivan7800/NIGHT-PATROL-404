"""Visual acceptance fixtures, actual keyboard vehicle control and live audio envelope.
Not a physical-device, human-play or listening test."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
import json
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
errors = []
with ThreadingHTTPServer(("127.0.0.1", 8804), partial(SimpleHTTPRequestHandler, directory=root)) as http:
    Thread(target=http.serve_forever, daemon=True).start()
    with sync_playwright() as pw:
        browser = pw.chromium.launch(args=["--enable-unsafe-swiftshader", "--use-gl=angle", "--use-angle=swiftshader"])
        p = browser.new_page(viewport={"width":1000,"height":650}, reduced_motion="no-preference")
        p.on("pageerror", lambda e: errors.append(str(e)))
        p.goto("http://127.0.0.1:8804/")
        p.get_by_role("button", name="Nueva campaña").click()
        p.wait_for_function("mode==='play'")
        p.evaluate("setQuality('low')")
        # Atlas pixels from actual Canvas, including nonempty alpha and phase variety.
        atlas = p.evaluate("""()=>{let g=ART.atlas.getContext('2d');return BESTIARY.map((_,i)=>{
          let unique=new Set();for(let f=0;f<8;f++){let [x,y]=ART.cells['beast'+i+'Frame'+f],data=g.getImageData(x*64,y*64,64,64).data;
            if(!data.some((v,j)=>j%4===3&&v))throw Error('Empty frame');unique.add(Array.from(data).join(','));
          }return unique.size
        })}""")
        assert len(atlas)==8 and min(atlas)>=3, atlas
        for i in range(8):
            p.evaluate("""i=>{let a=creatureAnchor(BESTIARY[i]);state.other=null;state.driving=false;state.gear='emf';state.flashlight=false;state.binocular=false;
              state.nightmare.active=null;state.nightmare.cooldown=180;state.director.dread.active=null;state.director.dread.wait=180;
              let r=i===6?55:14,found=false;for(let j=0;j<16;j++){let angle=j*Math.PI/8,x=a.x+Math.sin(angle)*r,z=a.z+Math.cos(angle)*r;
                if(!blocked(x,z,.32)&&creatureClear({x,z},{x:a.x,z:a.z})){state.x=x;state.z=z;state.yaw=Math.atan2(a.x-x,a.z-z);found=true;break}}
              state.worldTime=12;if(!found||!creaturePose(state,i).visible)throw Error("No usable visual fixture "+i);
            }""",i)
            p.wait_for_timeout(250)
            p.screenshot(path=f"visual-polish-creature-{i}.png")
        for i in range(11):
            p.evaluate("""i=>{let q=COUNTY_INTERIORS[i];state.driving=false;state.x=q.x;state.z=q.z+q.d/2-.65;state.yaw=Math.PI;state.flashlight=true}""",i)
            p.wait_for_timeout(250)
            p.screenshot(path=f"visual-polish-room-{i}.png")
        p.evaluate("""()=>{state.x=state.cx=0;state.z=state.cz=-240;state.yaw=state.cyaw=0;state.driving=true;speed=0;state.director.dread.wait=180;setRain(true)}""")
        p.keyboard.down("w")
        try:
            p.wait_for_function("speed>8",timeout=20000)
        finally:
            p.keyboard.up("w")
        p.wait_for_timeout(250)
        coast=p.evaluate("speed")
        assert coast>0,coast
        p.keyboard.down(" ")
        try:
            p.wait_for_function("speed===0",timeout=15000)
        finally:
            p.keyboard.up(" ")
        p.keyboard.down("s")
        try:
            p.wait_for_function("speed< -2",timeout=15000)
        finally:
            p.keyboard.up("s")
        p.keyboard.down(" ")
        try:
            p.wait_for_function("speed===0",timeout=15000)
        finally:
            p.keyboard.up(" ")
        p.screenshot(path="visual-polish-cockpit.png")
        p.wait_for_function("mix && audio.state==='running'")
        # A controlled director fixture with a live audio graph, no actual listening.
        cue=p.evaluate("""()=>{let s=normalizeCampaign(fresh());s.x=0;s.z=-240;s.yaw=0;s.director.dread.active={kind:1,x:12,z:-220,age:4};
          let p=adaptiveSoundProfile(s,true,true,false,0);return {silence:p.silence,dread:p.dread,caption:p.caption,pan:p.pan}}""")
        assert cue["silence"]<=.5 and cue["dread"]>=.6 and cue["caption"] and cue["pan"]>0,cue
        p.evaluate("""()=>{state.x=state.cx=0;state.z=state.cz=-240;state.director.dread.active={kind:1,x:12,z:-220,age:2,yaw:0,zone:0,noticed:true};state.director.dread.wait=100;setVolume(100)}""")
        p.wait_for_function("mix.dreadBed.gain.gain.value>.012",timeout=6000)
        peak=p.evaluate("""async()=>{const node=audio.createAnalyser();node.fftSize=2048;mix.limiter.connect(node);
          const data=new Float32Array(node.fftSize);let peak=0;for(let i=0;i<20;i++){await new Promise(r=>setTimeout(r,35));node.getFloatTimeDomainData(data);for(let v of data)peak=Math.max(peak,Math.abs(v))}mix.limiter.disconnect(node);return peak}""")
        assert .001<peak<1,peak
        assert not errors,errors
        browser.close()
        Path("qa-polish-report.json").write_text(json.dumps({"atlas_distinct_frames":atlas,"room_views":11,"creature_views":8,"coast_speed":coast,"cue":cue,"sampled_peak":peak,"runtime_errors":errors,"method":"position fixtures, keyboard acceleration/coasting/braking/reversing, live software browser audio samples"},ensure_ascii=False,indent=2))
