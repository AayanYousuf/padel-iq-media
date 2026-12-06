"""Original music + sound effects + optional voiceover for a lesson spec. Writes music.wav and (optionally) voice.wav."""
import json, subprocess, sys, os, wave, shutil, asyncio
import numpy as np
SR = 44100
PRESETS = {  # original progressions, nothing licensed
    "chill":  dict(bpm=96,  chords=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]], roots=[45,41,36,43]),
    "bright": dict(bpm=104, chords=[[48,52,55],[55,59,62],[57,60,64],[53,57,60]], roots=[36,43,45,41]),
    "driven": dict(bpm=112, chords=[[52,55,59],[48,52,55],[55,59,62],[50,54,57]], roots=[40,36,43,38]),
}
def mf(m): return 440 * 2 ** ((m - 69) / 12)
def lp(x, k):
    from scipy.signal import lfilter
    return lfilter([k], [1, -(1 - k)], x)
def make_music(spec, out):
    dur = spec["duration"]; n = int(SR * dur); t = np.arange(n) / SR; rng = np.random.default_rng(spec.get("seed", 7))
    P = PRESETS[spec.get("music", "chill")]; beat = 60 / P["bpm"]; bar = 4 * beat; sig = np.zeros(n)
    def add(s, st, g=1.0):
        i = int(st * SR); j = min(n, i + len(s))
        if 0 <= i < n and j > i: sig[i:j] += s[:j - i] * g
    def env(L, a, d): x = np.arange(L) / SR; return np.minimum(x / a, 1) * np.exp(-x / d)
    def tone(f, L, kind="tri"):
        x = np.arange(int(L * SR)) / SR
        return 2 / np.pi * np.arcsin(np.sin(2 * np.pi * f * x)) if kind == "tri" else np.sin(2 * np.pi * f * x)
    def kick():
        L = int(.35 * SR); x = np.arange(L) / SR; ph = 2 * np.pi * np.cumsum(120 * np.exp(-x * 18) + 45) / SR; return np.sin(ph) * np.exp(-x * 9)
    def clap():
        L = int(.22 * SR); x = np.arange(L) / SR; nz = rng.standard_normal(L); nz = nz - lp(nz, .08); return nz * np.exp(-x * 22) * .5
    def hat():
        L = int(.06 * SR); x = np.arange(L) / SR; nz = rng.standard_normal(L); nz = nz - lp(nz, .4); return nz * np.exp(-x * 70) * .25
    for b in range(int(dur / bar) + 1):
        c = P["chords"][b % 4]; st = b * bar
        for m in c: add(lp(tone(mf(m), bar + .4) * env(int((bar + .4) * SR), .5, 3.0) * .12, .25), st)
        r = tone(mf(P["roots"][b % 4]), beat * 2, "sin") * env(int(beat * 2 * SR), .01, .6) * .45
        add(r, st); add(r, st + beat * 2.5, .8)
        for k in range(8):
            add(tone(mf(c[[0,1,2,1,0,1,2,1][k]] + 12), .4) * env(int(.4 * SR), .005, .12) * .16, st + k * beat / 2)
    for bt in range(int(dur / beat) + 1):
        ts = bt * beat
        if bt % 4 in (0, 2): add(kick(), ts, .85)
        if bt % 4 in (1, 3): add(clap(), ts, .6)
        add(hat(), ts + beat / 2, .8); add(hat(), ts, .4)
    def pop(ts): L = int(.12 * SR); x = np.arange(L) / SR; add(np.sin(2 * np.pi * (700 * np.exp(-x * 30) + 300) * x) * np.exp(-x * 40) * .6, ts)
    def thud(ts, g=.9): L = int(.5 * SR); x = np.arange(L) / SR; add(np.sin(2 * np.pi * (90 * np.exp(-x * 8) + 40) * x) * np.exp(-x * 7) * g, ts)
    def whoosh(ts): L = int(.5 * SR); x = np.arange(L) / SR; add(lp(rng.standard_normal(L), .05) * np.sin(np.pi * x / .5) ** 2 * 3, ts, .5)
    def chime(ts):
        for f in (880, 1318.5): L = int(.8 * SR); x = np.arange(L) / SR; add(np.sin(2 * np.pi * f * x) * np.exp(-x * 5) * .25, ts)
    def tick(ts): L = int(.08 * SR); x = np.arange(L) / SR; add(np.sin(2 * np.pi * 1200 * x) * np.exp(-x * 60) * .5, ts)
    def ding(ts): chime(ts); L = int(.6 * SR); x = np.arange(L) / SR; add(np.sin(2 * np.pi * 1760 * x) * np.exp(-x * 6) * .2, ts + .08)
    fx = dict(pop=pop, thud=thud, whoosh=whoosh, chime=chime, tick=tick, ding=ding)
    for ts, kind in spec.get("sfx", []): fx[kind](ts)
    sig *= np.minimum(t / .8, 1) * np.minimum((dur - t) / 1.6, 1); sig = sig / np.max(np.abs(sig)) * .55
    w = wave.open(out, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.stack([sig, sig], 1) * 32767).astype(np.int16).tobytes()); w.close()
def tts(text, path):
    """Try Microsoft Edge neural voice (no key, needs internet); fall back to espeak-ng (robotic) if unavailable."""
    voice = os.environ.get("PADEL_VOICE", "en-GB-RyanNeural")
    try:
        import edge_tts, ssl, edge_tts.communicate as _ec
        _ca = os.environ.get("CCR_CA", "/root/.ccr/ca-bundle.crt")
        if os.path.exists(_ca): _ec.SSL_CTX = ssl.create_default_context(cafile=_ca)
        asyncio.run(edge_tts.Communicate(text, voice, rate=os.environ.get("PADEL_RATE", "+10%")).save(path))
        tmpf = path + ".trim.mp3"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", path, "-af", "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse", tmpf], check=True); os.replace(tmpf, path); return "edge-tts"
    except Exception as e:
        if os.environ.get("PADEL_ALLOW_ROBOTIC") == "1" and shutil.which("espeak-ng"):
            subprocess.run(["espeak-ng", "-v", "en-gb", "-s", "158", "-w", path, text], check=True); return "espeak-ng (fallback, robotic)"
        raise SystemExit("VOICE_UNAVAILABLE: neural voice failed (" + str(e)[:120] + "). Rebuild with --no-voice.")
def make_voice(spec, outdir, out):
    lines = spec.get("voice", []); 
    if not lines: return None
    inputs, filt, used = [], [], set()
    for i, (t, text) in enumerate(lines):
        p = os.path.join(outdir, f"v{i}.mp3"); used.add(tts(text, p))
        dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))
        nxt = lines[i + 1][0] if i + 1 < len(lines) else spec["duration"]
        if t + dur > nxt + .05: print(f"WARNING voice line {i} runs {t+dur-nxt:.1f}s into the next line or the end; shorten it")
        inputs += ["-i", p]; filt.append(f"[{i}:a]aresample={SR},aformat=channel_layouts=stereo,adelay={int(t*1000)}:all=1[a{i}]")
    mix = "".join(f"[a{i}]" for i in range(len(lines))) + f"amix=inputs={len(lines)}:normalize=0,apad=whole_dur={spec['duration']}[v]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(filt + [mix]), "-map", "[v]", "-t", str(spec["duration"]), out], check=True)
    print("voice engine:", ", ".join(used)); return out
if __name__ == "__main__":
    spec = json.load(open(sys.argv[1])); od = sys.argv[2]; os.makedirs(od, exist_ok=True)
    make_music(spec, os.path.join(od, "music.wav")); make_voice(spec, od, os.path.join(od, "voice.wav"))
