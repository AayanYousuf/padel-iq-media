"""spec.json -> finished MP4 (frames + music + sfx + optional voice, ducked and loudness normalised).
Usage: python tools/build.py specs/x.json out.mp4 [--no-voice] [--preview]"""
import json, os, subprocess, sys, tempfile, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import render, audio
spec_path, out = sys.argv[1], sys.argv[2]; spec = json.load(open(spec_path))
if "--no-voice" in sys.argv: spec.pop("voice", None)
tmp = tempfile.mkdtemp(prefix="padeliq_"); fr = os.path.join(tmp, "f")
tmp_spec = os.path.join(tmp, "spec.json"); json.dump(spec, open(tmp_spec, "w"))
if "--preview" in sys.argv:
    ts = [spec["duration"] * x for x in (.1, .3, .5, .7, .9)]; render.render(tmp_spec, fr, ts); print("stills in", fr); sys.exit()
render.render(tmp_spec, fr); audio.make_music(spec, os.path.join(tmp, "music.wav")); v = audio.make_voice(spec, tmp, os.path.join(tmp, "voice.wav"))
cmd = ["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(spec.get("fps", 30)), "-i", os.path.join(fr, "%04d.png"), "-i", os.path.join(tmp, "music.wav")]
if v:
    cmd += ["-i", v, "-filter_complex", "[1:a]volume=.9[m];[2:a]asplit[v1][v2];[m][v2]sidechaincompress=threshold=0.02:ratio=10:attack=15:release=300[md];[md][v1]amix=inputs=2:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=7[a]", "-map", "0:v", "-map", "[a]"]
else:
    cmd += ["-af", "loudnorm=I=-16:TP=-1.5:LRA=7"]
cmd += ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out]
subprocess.run(cmd, check=True); print("built", out)
