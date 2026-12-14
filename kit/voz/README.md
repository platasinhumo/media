# Voz narrada (prueba desde el 13-dic-2026)
- Motor: Piper (`pip install --break-system-packages piper-tts`), sin costo y 100 % en la nube.
- Voz: `es_MX-claude-high` (licencia y ficha en https://huggingface.co/rhasspy/piper-voices). Guardada aquí para que la sesión no dependa de la red.
- Generar una línea: `echo "texto" | python3 -m piper -m kit/voz/es_MX-claude-high.onnx -f linea.wav --length-scale 0.92 --sentence-silence 0.15`
- Una línea por escena, que quepa en su `dur` (la voz va a ~2,7 palabras por segundo). Mezcla: música al 20 %, voz al 110 %, `alimiter=limit=0.89`; cada línea con `adelay` al inicio de su escena (+0,15 s).
- Estado: prueba enviada al dueño el 13-dic (`2026-12-19`, retiro de efectivo). **No publicar con voz hasta que el dueño la apruebe**; si la aprueba, entra como experimento (E5: con voz vs sin voz) y se integra en `psh_v4.py`.

## Opción 2 · Kokoro (13-dic, después de que el dueño dijo que Piper "se oye muy IA")
- Kokoro-82M, licencia Apache 2.0 (uso comercial permitido), voces en español `ef_dora` (mujer), `em_alex` y `em_santa` (hombre). Corre en CPU en la nube.
- Instalar: `pip install --break-system-packages kokoro-onnx soundfile` y `apt-get install -y espeak-ng`. Modelos (350 MB, no caben en el repo): `https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx` y `voices-v1.0.bin` (se bajan de GitHub en cada sesión).
- Clave de fluidez: generar la narración **en una sola toma** (todo el guion junto, tono conversacional), no línea por línea. Velocidad 1.15. Un guion de ~65 palabras dura ~19 s.
- Ejemplo: `kokoro_ejemplo.py`. Mezcla: voz al 130 % desde 0,2 s, música al 18 %, `alimiter=limit=0.89`.
- Descartados: el paquete `kokoro` (pide Python < 3.13 y PyTorch de un dominio bloqueado); XTTS y F5-TTS (licencias no comerciales); servicios pagos (ElevenLabs) mientras haya opción gratis.
- Estado: dos pruebas (mujer y hombre) enviadas al dueño. Sin publicar hasta su visto bueno.
