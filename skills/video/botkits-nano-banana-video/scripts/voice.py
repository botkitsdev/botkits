#!/usr/bin/env python3
"""Voice for a Short: Kokoro (local, a stock voice, never a cloned one) speaks each line of
scene.json from its slot's start. A line that overflows its slot is re-spoken faster (up to MAX_SPEED);
if it still overflows, the run says so and exits 1.

    KOKORO_DIR=~/models ~/.venvs/kokoro/bin/python voice.py scene.json <outdir>
    -> <outdir>/voice.wav (24 kHz mono), <outdir>/voice-times.json, <outdir>/captions-en.srt, <outdir>/takes/
No audio goes into git.
"""
import hashlib
import json
import os
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

SR = 24000
MAX_SPEED = 1.2
KOKORO = Path(os.environ.get("KOKORO_DIR", Path.home() / "models"))


def trim(a, thr=0.008):
    idx = np.where(np.abs(a) > thr)[0]
    if not len(idx):
        return a
    return a[max(0, idx[0] - int(0.02 * SR)): idx[-1] + int(0.06 * SR)]


def srt_time(t):
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    scene, out = Path(sys.argv[1]), Path(sys.argv[2])
    spec = json.loads(scene.read_text())
    from kokoro_onnx import Kokoro
    k = Kokoro(str(KOKORO / "kokoro-v1.0.onnx"), str(KOKORO / "voices-v1.0.bin"))
    voice, base = spec["voice"]["voice"], spec["voice"].get("speed", 1.0)
    (out / "takes").mkdir(parents=True, exist_ok=True)

    def say(text, speed):
        key = hashlib.sha1(f"{voice}|{speed:.3f}|{text}".encode()).hexdigest()[:12]
        f = out / "takes" / f"{key}.wav"
        if f.exists():
            return sf.read(f)[0].astype(np.float32)
        s, sr = k.create(text, voice=voice, speed=speed, lang="en-us")
        if sr != SR:
            sys.exit(f"kokoro returned {sr} Hz, expected {SR}")
        s = trim(np.asarray(s, dtype=np.float32))
        sf.write(f, s, SR)
        return s

    track = np.zeros(int(spec["duration"] * SR), dtype=np.float32)
    times, fails = [], []
    for line in spec["lines"]:
        s0, s1 = line["slot"]
        speed = base
        while True:
            take = say(line.get("tts", line["text"]), speed)
            dur = len(take) / SR
            if s0 + dur <= s1 + 0.05 or speed >= MAX_SPEED - 1e-6:
                break
            speed = min(MAX_SPEED, speed * min(1.06, dur / (s1 - s0) + 0.01))
        if s0 + dur > s1 + 0.05:
            fails.append((s0, s1, round(dur, 2)))
        a0 = int(s0 * SR)
        track[a0:a0 + len(take)] += take[: len(track) - a0]
        times.append({"text": line["text"], "start": round(s0, 3), "end": round(s0 + dur, 3), "speed": round(speed, 3)})
        print(f"{s0:5.2f}-{s1:5.2f}: {dur:4.2f} s at {speed:.2f}  {line['text']}")
    peak = float(np.abs(track).max()) or 1.0
    sf.write(out / "voice.wav", track * (0.89 / peak), SR)
    (out / "voice-times.json").write_text(json.dumps({"voice": voice, "lines": times}, indent=1) + "\n")
    srt = [f"{i}\n{srt_time(t['start'])} --> {srt_time(t['end'])}\n{t['text']}\n" for i, t in enumerate(times, 1)]
    (out / "captions-en.srt").write_text("\n".join(srt))
    if fails:
        sys.exit(f"over slot: {fails}")


if __name__ == "__main__":
    main()
