import soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro("kokoro-v1.0.onnx", "voices-v1.0.bin")
txt = ("¿Sacas efectivo con la tarjeta de crédito? Ojo con esto. Si retiras doscientos, en un mes terminas pagando doscientos quince: "
       "comisión, cajero, e intereses desde el primer día. En cambio, una compra normal, pagada a tiempo, te sale en cero. "
       "Si necesitas efectivo, usa la débito. Y si ya lo sacaste, págalo de una. Mándaselo a quien siempre saca plata con la tarjeta.")
for v in ("ef_dora", "em_alex"):
    a, sr = k.create(txt, voice=v, speed=1.15, lang="es"); sf.write(f"n_{v}.wav", a, sr); print(v, round(len(a)/sr, 2))
