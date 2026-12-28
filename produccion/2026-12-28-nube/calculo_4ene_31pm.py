"""4-ene (nevera a cuota semanal, recibo/ink, genérico y pesos) y 31-dic 7 p. m. (semanas para pensionarse en 2027, quiz/verde)."""
import json, os
O = os.path.dirname(os.path.abspath(__file__))
f = lambda x: "$" + f"{round(x):,}".replace(",", ".")
def sv(k, x): json.dump(x, open(f"{O}/spec_{k}.json", "w"), ensure_ascii=False, indent=1)
def tasa(P, c, n):
    a, b = 0, .1
    for _ in range(200):
        m = (a + b) / 2
        if c * (1 - (1 + m) ** -n) / m > P: a = m
        else: b = m
    return m
def nevera(P, c, co):
    i = tasa(P, c, 104); ea = (1 + i) ** 52 - 1
    T = c * 104; g = T - P
    c1 = P * i / (1 - (1 + i) ** -52); g1 = c1 * 52 - P
    pct = f"{ea*100:.1f}".replace(".", ",")
    c1s = f(c1) if co else "$" + f"{c1:.2f}".replace(".", ",")
    print(f(P), "semanal", f(c), "total", f(T), "más", f(g), "EA", pct, "| 52 semanas", c1s, "de más", f(g1), "ahorro", f(g - g1))
    x = {"formato": "recibo", "fondo": "ink", "hook": f"“Solo {f(c)} a la semana”",
     "portada": {"texto": "La cuota semanal de la nevera te cuesta", "cifra": f(g), "abajo": "Además del precio"},
     "escenas": [
      {"type": "recibo", "dur": 7.0, "titulo_recibo": "NEVERA A CRÉDITO", "lineas": [["Precio", f(P)], ["Pagas por semana", f(c)], ["Semanas", "x 104"]], "total": ["PAGAS", int(T)], "sello": f"{f(g)} MÁS"},
      {"type": "compara", "dur": 5.0, "titulo": "Lo que pagas de más:", "filas": [["En 104 semanas", f(g), True], ["En 52 semanas", f(g1), False]], "nota": "La misma nevera, la misma tasa."},
      {"type": "pasos", "dur": 6.0, "titulo": "Antes de firmar:", "pasos": ["Pregunta cuántas semanas son.", "Multiplica cuota por semanas.", "Compara con el precio de contado."]},
      {"type": "cta", "dur": 5.0, "a": "Mándaselo a quien va a cambiar la nevera.", "b": "¿A cuántas cuotas sacaste la tuya?",
       "supuestos": ("En pesos colombianos. " if co else "") + f"Ejemplo ilustrativo: nevera de {f(P)} a 104 cuotas semanales de {f(c)} = {f(T)} (equivale a {pct} % efectivo anual). A 52 semanas con la misma tasa: cuota de {c1s}, {f(g1)} de más. Sin seguros ni cuota inicial. Cambia por almacén."}]}
    if co:
        x["voz"] = "em_alex"
        x["narracion"] = "Veinticuatro mil a la semana por una nevera suena a nada. Pero son ciento cuatro semanas: dos años pagando. La nevera vale dos millones y terminas pagando casi dos millones quinientos mil. En un año pagarías la mitad de esos intereses. Antes de firmar, pregunta cuántas semanas son, multiplica, y compara con el precio de contado."
    return x
sv("2027-01-04", nevera(500, 6, False)); sv("2027-01-04-co", nevera(2_000_000, 24_000, True))
# Semanas: sentencia C-197 de 2023, mujeres 1.250 en 2026 y 25 menos cada año hasta 1.000 en 2036. Hombres 1.300.
M = {a: 1250 - 25 * (a - 2026) for a in range(2026, 2037)}; assert M[2027] == 1225 and M[2036] == 1000
print("diferencia", 1300 - M[2027], "semanas =", round((1300 - M[2027]) / 52, 1), "años")
sv("2026-12-31-pm", {"formato": "quiz", "fondo": "verde", "hook": "¿Semanas para pensionarte?",
 "portada": {"texto": "Semanas que le piden a una mujer en 2027", "cifra": "1.225", "abajo": "Para la pensión"},
 "escenas": [
  {"type": "quiz", "dur": 7.0, "pregunta": "Eres mujer y cumples 57 en 2027. ¿Cuántas semanas te piden?", "opciones": [{"letra": "A", "titulo": "1.300", "detalle": "igual que a un hombre"}, {"letra": "B", "titulo": "1.225", "detalle": "75 menos"}], "pide": "Comenta A o B."},
  {"type": "revela", "dur": 5.0, "titulo": "Es la B. En 2027:", "filas": [["Mujer, 57 años", "1.225", True], ["Hombre, 62 años", "1.300", False]], "nota": "A ellas les bajan 25 cada año."},
  {"type": "pasos", "dur": 6.0, "titulo": "Haz esto en enero:", "pasos": ["Pide tu historia laboral gratis.", "Busca meses que falten.", "Reclama los que sí trabajaste."]},
  {"type": "cta", "dur": 5.0, "a": "Mándaselo a una mujer de más de 50.", "b": "¿Cuántas semanas llevas tú?",
   "supuestos": "En Colombia, régimen público (Colpensiones). Mujeres: 1.250 semanas en 2026, 1.225 en 2027 y 25 menos cada año hasta 1.000 en 2036 (sentencia C-197 de 2023). Hombres: 1.300. En fondos privados las reglas son otras. La reforma pensional (Ley 2381 de 2024) está prevista para el 1 de abril de 2027: confirma tu caso con tu fondo."}],
 "voz": "em_alex",
 "narracion": "¿Cuántas semanas le piden a una mujer para pensionarse en Colpensiones? En dos mil veintisiete son mil doscientas veinticinco, con cincuenta y siete años. A los hombres les siguen pidiendo mil trescientas, con sesenta y dos. A ellas les bajan veinticinco semanas cada año. Pide gratis tu historia laboral, revisa si faltan meses, y reclama los que sí trabajaste."})
