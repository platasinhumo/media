# Voz narrada (prueba desde el 13-dic-2026)
- Motor: Piper (`pip install --break-system-packages piper-tts`), sin costo y 100 % en la nube.
- Voz: `es_MX-claude-high` (licencia y ficha en https://huggingface.co/rhasspy/piper-voices). Guardada aquí para que la sesión no dependa de la red.
- Generar una línea: `echo "texto" | python3 -m piper -m kit/voz/es_MX-claude-high.onnx -f linea.wav --length-scale 0.92 --sentence-silence 0.15`
- Una línea por escena, que quepa en su `dur` (la voz va a ~2,7 palabras por segundo). Mezcla: música al 20 %, voz al 110 %, `alimiter=limit=0.89`; cada línea con `adelay` al inicio de su escena (+0,15 s).
- Estado: prueba enviada al dueño el 13-dic (`2026-12-19`, retiro de efectivo). **No publicar con voz hasta que el dueño la apruebe**; si la aprueba, entra como experimento (E5: con voz vs sin voz) y se integra en `psh_v4.py`.
