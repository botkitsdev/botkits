#!/usr/bin/env bash
# Build one Short end to end: voice, picture, mix (optional music, ducked under the voice), -14 LUFS.
#   bash build.sh <scene.json> <layers-dir> <out-dir> [music.wav] [music-start-seconds]
# Writes <out-dir>/short.mp4, captions-en.srt, voice-times.json.
# Kokoro: KOKORO_DIR (default ~/models) holds kokoro-v1.0.onnx + voices-v1.0.bin. PY_KOKORO picks the Python.
set -euo pipefail
scene=${1:?scene.json}; layers=${2:?layers dir}; out=${3:?out dir}; music=${4:-}; mstart=${5:-0}
here=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$out"
dur=$(python3 -c "import json;print(json.load(open('$scene'))['duration'])")
py=${PY_KOKORO:-python3}

KOKORO_DIR=${KOKORO_DIR:-~/models} "$py" "$here/voice.py" "$scene" "$out"
python3 "$here/nb3_scene.py" "$scene" --layers "$layers" --times "$out/voice-times.json" --out "$out/picture.mp4"

pre="$out/pre.wav"
if [ -n "$music" ]; then
  ffmpeg -hide_banner -loglevel error -y -i "$out/voice.wav" -ss "$mstart" -i "$music" -filter_complex \
    "[0:a]aresample=48000,aformat=sample_rates=48000:channel_layouts=stereo,apad=whole_dur=$dur,asplit=2[v][key];[1:a]aresample=48000,aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:$dur,afade=t=in:d=0.3,afade=t=out:st=$(python3 -c "print($dur-0.8)"):d=0.8,volume=0.18[mu];[mu][key]sidechaincompress=threshold=0.02:ratio=6:attack=20:release=400[duck];[v][duck]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.35:attack=3:release=60:level=false[a]" \
    -map "[a]" "$pre"
else
  ffmpeg -hide_banner -loglevel error -y -i "$out/voice.wav" -af \
    "aresample=48000,aformat=sample_rates=48000:channel_layouts=stereo,apad=whole_dur=$dur" "$pre"
fi
j=$(ffmpeg -hide_banner -i "$pre" -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
v() { echo "$j" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -hide_banner -loglevel error -y -i "$out/picture.mp4" -i "$pre" -map 0:v -map 1:a -c:v copy \
  -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(v input_i):measured_TP=$(v input_tp):measured_LRA=$(v input_lra):measured_thresh=$(v input_thresh):offset=$(v target_offset):linear=true,aresample=48000" \
  -c:a aac -b:a 192k -shortest -movflags +faststart "$out/short.mp4"
rm -f "$pre"
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate:format=duration -of compact "$out/short.mp4"
ffmpeg -hide_banner -i "$out/short.mp4" -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):" | tail -2
