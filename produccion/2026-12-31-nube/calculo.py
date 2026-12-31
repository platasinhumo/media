"""9-ene (horas extra de noche con el minimo 2027, quiz/crema), generico y pesos; 4-ene 7 p. m. (tasa de usura de enero, recibo/ink)."""
import json, os
O = os.path.dirname(os.path.abspath(__file__))
f = lambda x: "$" + f"{round(x):,}".replace(",", ".")
def sv(k, x): json.dump(x, open(f"{O}/spec_{k}.json", "w"), ensure_ascii=False, indent=1)
FIN = " Síguenos, que mañana hay otra."

# Hora = sueldo / 210 (jornada de 42 h semanales, Ley 2101 de 2021). Extra diurna +25 %, extra nocturna +75 % (CST art. 168).
def extra(S, co):
    h = S / 210
    a, b, dia = round(2 * h), round(2 * h * 1.75), round(2 * h * 1.25)
    print("hora", h, "2 h normales", f(a), "2 h extra diurnas", f(dia), "2 h extra nocturnas", f(b))
    gana = "Ganas el mínimo" if co else f"Ganas {f(S)}"
    x = {"formato": "quiz", "fondo": "crema", "hook": "¿Te pagan las horas extra?",
     "portada": {"texto": "Te quedas 2 horas más de noche. Te deben", "cifra": f(b), "abajo": "Con el mínimo de 2027" if co else f"Con un sueldo de {f(S)}"},
     "escenas": [
      {"type": "quiz", "dur": 7.0, "pregunta": f"{gana}. ¿Cuánto te deben por 2 horas extra de noche?", "opciones": [{"letra": "A", "titulo": f(a), "detalle": "hora normal"}, {"letra": "B", "titulo": f(b), "detalle": "con recargo"}], "pide": "Comenta A o B."},
      {"type": "revela", "dur": 5.0, "titulo": "Es la B. Dos horas:", "filas": [["De día", dia, False], ["De noche", b, True]], "nota": "La noche empieza a las 7."},
      {"type": "pasos", "dur": 6.0, "titulo": "Para que te paguen:", "pasos": ["Anota día, entrada y salida.", "Divide tu sueldo en 210.", "Compara con tu desprendible."]},
      {"type": "cta", "dur": 5.0, "a": "Mándaselo a quien sale tarde del trabajo.", "b": "¿Te pagan las horas extra? Responde sí o no.",
       "supuestos": ("En pesos colombianos. " if co else "Regla de Colombia; en otros países cambia. ") + f"Sueldo de {f(S)} ÷ 210 horas al mes (jornada de 42 horas semanales, Ley 2101 de 2021) = {f(h)} la hora. Extra diurna: 25 % más; extra nocturna: 75 % más (Código Sustantivo del Trabajo, artículo 168). Noche: de 7 p. m. a 6 a. m. (Ley 2466 de 2025). No aplica a cargos de dirección o confianza."}]}
    if co:
        x["voz"] = "ef_dora"
        x["narracion"] = "Si te quedas dos horas más de noche en el trabajo, con el mínimo te deben treinta y dos mil pesos. No dieciocho mil, que es la hora normal. La hora extra de noche se paga con setenta y cinco por ciento más, y la de día con veinticinco. Y la noche empieza a las siete. Anota tus horas y compáralas con tu desprendible." + FIN
    return x
sv("2027-01-09", extra(2_100, False)); sv("2027-01-09-co", extra(1_927_746, True))

# Usura consumo y ordinario: enero 2027 28,40 % EA; diciembre 2026 29,27 % EA (Superfinanciera).
m = lambda ea: (1 + ea) ** (1 / 12) - 1
D = 1_000_000
e, d = round(D * m(.2840)), round(D * m(.2927))
print("mensual enero", m(.2840), f(e), "diciembre", m(.2927), f(d))
pm = f"{m(.2840)*100:.2f} %".replace(".", ",")
sv("2027-01-04-pm", {"formato": "recibo", "fondo": "ink", "hook": "Tasa de usura: enero 2027",
 "portada": {"texto": "Por cada $1 millón que debes en la tarjeta, máximo te cobran", "cifra": f(e), "abajo": "Al mes, en enero de 2027"},
 "escenas": [
  {"type": "recibo", "dur": 7.0, "titulo_recibo": "TU TARJETA EN ENERO", "lineas": [["Debes", f(D)], ["Tope al año", "28,40 %"], ["Tope al mes", pm]], "total": ["MÁXIMO", e], "sello": "MÁS ES USURA"},
  {"type": "compara", "dur": 5.0, "titulo": "La tasa de usura bajó:", "filas": [["Diciembre", "29,27 %", True], ["Enero", "28,40 %", False]], "nota": "Es el tope legal en Colombia."},
  {"type": "pasos", "dur": 6.0, "titulo": "Haz esta cuenta:", "pasos": ["Mira cuánto debes en total.", f"Por cada millón, {f(e)}.", "¿Te cobran más? Reclama."]},
  {"type": "cta", "dur": 5.0, "a": "Mándaselo a quien debe en la tarjeta.", "b": "¿Qué tasa te cobran? Responde con el número.",
   "supuestos": f"En pesos colombianos. Tasa de usura para crédito de consumo y ordinario, 1 al 31 de enero de 2027: 28,40 % efectivo anual (Superfinanciera, Resolución 2148 de 2026), igual a {pm} mensual. Un mes de intereses sobre {f(D)}: {f(e)}. No incluye cuota de manejo ni seguros. El crédito de bajo monto y el productivo tienen otros topes."}],
 "voz": "ef_dora",
 "narracion": "Por cada millón que debes en la tarjeta, en enero te pueden cobrar máximo veintiún mil pesos de intereses al mes. Ese tope se llama tasa de usura, y bajó: pasó de veintinueve coma veintisiete a veintiocho coma cuarenta por ciento al año. Haz la cuenta con tu extracto. Si te cobran más que eso, reclama." + FIN})
