"""Agrega narración (Kokoro, una sola toma) a un video ya renderizado.
Uso: python3 kit/voz/narrar.py VIDEO_IN.mp4 SPEC.json VIDEO_OUT.mp4 [DIR_MODELOS]
El spec debe traer "narracion" (texto, tono conversacional, ~60-65 palabras para 23 s) y "voz"
("ef_dora" mujer, "em_alex" hombre). Modelos: kokoro-v1.0.onnx y voices-v1.0.bin en DIR_MODELOS
(por defecto /tmp/kokoro; si faltan se bajan de GitHub). Requiere: pip kokoro-onnx soundfile, apt espeak-ng.
Sale con error si la voz no cabe (duración del video - 1,2 s) ni a velocidad 1,3: acorta el texto."""
import json, os, subprocess, sys, urllib.request
import soundfile as sf
vin, spec, vout = sys.argv[1:4]
d = sys.argv[4] if len(sys.argv) > 4 else "/tmp/kokoro"
os.makedirs(d, exist_ok=True)
base = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"
for f in ("kokoro-v1.0.onnx", "voices-v1.0.bin"):
    p = os.path.join(d, f)
    if not os.path.exists(p) or os.path.getsize(p) < 10_000_000:
        urllib.request.urlretrieve(base + f, p)
from kokoro_onnx import Kokoro
s = json.load(open(spec))
txt, voz = s["narracion"], s.get("voz", "ef_dora")
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", vin]))
k = Kokoro(os.path.join(d, "kokoro-v1.0.onnx"), os.path.join(d, "voices-v1.0.bin"))
for sp in (1.15, 1.2, 1.25, 1.3):
    a, sr = k.create(txt, voice=voz, speed=sp, lang="es")
    if len(a) / sr <= dur - 1.2:
        break
else:
    sys.exit(f"La narración dura {len(a)/sr:.1f} s y el video {dur:.1f} s: acorta el texto.")
wav = vout + ".voz.wav"
sf.write(wav, a, sr)
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", vin, "-i", wav, "-filter_complex",
    "[1]adelay=200|200,aresample=44100,volume=1.3[v];[0:a]volume=0.18[m];[m][v]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.89[o]",
    "-map", "0:v", "-map", "[o]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", vout], check=True)
os.remove(wav)
print(f"ok voz={voz} velocidad={sp} narración={len(a)/sr:.1f}s video={dur:.1f}s")
