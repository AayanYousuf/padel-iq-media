"""Render a lesson spec to PNG frames with headless Chromium. Usage: render.py spec.json outdir [--stills t1,t2]"""
import base64, json, os, sys, pathlib
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
def render(spec_path, outdir, stills=None):
    spec = json.load(open(spec_path)); fps = spec.get("fps", 30)
    os.makedirs(outdir, exist_ok=True)
    times = stills if stills else [i / fps for i in range(int(spec["duration"] * fps))]
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
        errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.add_init_script("window.RENDER=1;window.SPEC=" + json.dumps(spec) + ";")
        pg.goto("file://" + str(ROOT / "engine" / spec.get("engine", "engine.html"))); pg.wait_for_function("window.READY", timeout=20000)
        for i, t in enumerate(times):
            d = pg.evaluate("(ms)=>{draw(ms);return document.querySelector('canvas').toDataURL('image/png')}", t * 1000)
            name = f"still_{t:.1f}.png" if stills else f"{i:04d}.png"
            open(os.path.join(outdir, name), "wb").write(base64.b64decode(d.split(",")[1]))
        b.close()
    if errs: raise SystemExit("Engine errors: " + "; ".join(errs[:3]))
if __name__ == "__main__":
    st = None
    if "--stills" in sys.argv: st = [float(x) for x in sys.argv[sys.argv.index("--stills") + 1].split(",")]
    render(sys.argv[1], sys.argv[2], st)
