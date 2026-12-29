"""6-ene (cesantias consignadas tarde, recibo/crema), 7-ene (derecho de retracto, quiz/ink), genericos y pesos; 2-ene 7 p. m. (incapacidad, quiz/ink)."""
import json, os
O = os.path.dirname(os.path.abspath(__file__))
f = lambda x: "$" + f"{round(x):,}".replace(",", ".")
def sv(k, x): json.dump(x, open(f"{O}/spec_{k}.json", "w"), ensure_ascii=False, indent=1)

# Ley 50 de 1990, art. 99: consignar antes del 15 de febrero; un dia de salario por cada dia de retardo.
def ces(S, co):
    d = S / 30; assert d == int(d); d = int(d); t30, t10 = d * 30, d * 10
    print("cesantias", f(S), f(d), f(t10), f(t30))
    x = {"formato": "recibo", "fondo": "crema", "hook": "¿Te consignan tarde?",
     "portada": {"texto": "Si te consignan tarde las cesantías, te deben", "cifra": f(d), "abajo": "Por cada día de atraso"},
     "escenas": [
      {"type": "recibo", "dur": 7.0, "titulo_recibo": "CESANTÍAS TARDE", "lineas": [["Sueldo al mes", f(S)], ["Un día de sueldo", f(d)], ["Días de atraso", "x 30"]], "total": ["TE DEBEN", t30], "sello": "A TU FAVOR"},
      {"type": "compara", "dur": 5.0, "titulo": "Lo que te deben:", "filas": [["10 días tarde", f(t10), False], ["30 días tarde", f(t30), True]], "nota": "Además de tus cesantías."},
      {"type": "pasos", "dur": 6.5, "titulo": "El 15 de febrero:", "pasos": ["Mira tu saldo en el fondo.", "¿No está? Reclama por escrito.", "¿No responden? Ministerio del Trabajo."]},
      {"type": "cta", "dur": 5.0, "a": "Mándaselo a quien trabaja con contrato.", "b": "¿Te consignaron a tiempo? Responde sí o no.",
       "supuestos": (f"En pesos colombianos. " if co else "Regla de Colombia; en otros países cambia. Ejemplo ilustrativo. ") + f"Las cesantías del año se consignan antes del 15 de febrero; si no, un día de salario por cada día de retardo (Ley 50 de 1990, artículo 99). {f(S)} / 30 = {f(d)}; x 30 = {f(t30)}. Si la empresa no paga, lo decide un juez, que puede negarla si hubo buena fe."}]}
    if co:
        x["voz"] = "em_alex"
        x["narracion"] = "Si tu empresa te consigna tarde las cesantías, te debe plata. En Colombia el plazo es hasta el catorce de febrero. Desde ahí, por cada día de atraso, la ley ordena un día de tu sueldo. Si ganas dos millones cuatrocientos mil, son ochenta mil diarios. Ese día revisa tu saldo en el fondo. Si no está, reclama por escrito."
    return x
sv("2027-01-06", ces(2_400, False)); sv("2027-01-06-co", ces(2_400_000, True))

# Ley 1480 de 2011, art. 47 (5 dias habiles) y Ley 2439 de 2024, art. 3 (devolucion en 15 dias calendario).
def ret(P, co):
    x = {"formato": "quiz", "fondo": "ink", "hook": "¿Te arrepentiste?",
     "portada": {"texto": "Compraste por internet y no te gustó. Te devuelven", "cifra": f(P), "abajo": "Si avisas a tiempo"},
     "escenas": [
      {"type": "quiz", "dur": 7.0, "pregunta": "Compras una licuadora por internet y no te gusta. ¿Qué te toca?", "opciones": [{"letra": "A", "titulo": "Un cambio", "detalle": "o un bono"}, {"letra": "B", "titulo": "Tu plata", "detalle": f"los {f(P)}"}], "pide": "Comenta A o B."},
      {"type": "revela", "dur": 5.5, "titulo": "Es la B. Los plazos:", "filas": [["Tú avisas en", "5 días", True], ["Te pagan en", "15 días", False]], "nota": "Los 5 son hábiles, desde que llega."},
      {"type": "pasos", "dur": 6.0, "titulo": "Se llama retracto:", "pasos": ["Escribe que ejerces el retracto.", "Devuélvelo sin usar.", "Guarda la guía de envío."]},
      {"type": "cta", "dur": 5.0, "a": "Mándaselo a quien compra todo por internet.", "b": "¿Has devuelto una compra? Responde sí o no.",
       "supuestos": ("En pesos colombianos. " if co else "Regla de Colombia; en otros países cambia. Precio ilustrativo. ") + "Derecho de retracto: 5 días hábiles desde la entrega (Ley 1480 de 2011, artículo 47) y devolución en máximo 15 días calendario (Ley 2439 de 2024). El envío de vuelta lo pagas tú. No aplica a productos de uso personal, a la medida o perecederos, entre otros."}]}
    if co:
        x["voz"] = "ef_dora"
        x["narracion"] = "Compraste por internet y no te gustó. No tienes que aceptar un cambio ni un bono: te deben devolver la plata. En Colombia se llama derecho de retracto. Tienes cinco días hábiles desde que te llega para avisar, y ellos tienen quince días para pagarte. Escríbeles que ejerces el retracto, devuélvelo sin usar, y guarda la guía."
    return x
sv("2027-01-07", ret(80, False)); sv("2027-01-07-co", ret(300_000, True))

# Incapacidad de origen comun: 2/3 del salario los primeros 90 dias (CST art. 227), nunca menos del minimo (C-543 de 2007).
S, MIN = 3_000_000, 1_927_746
p = S * 2 / 3; assert p >= MIN
print("incapacidad", f(p), "pierde", f(S - p))
sv("2027-01-02-pm", {"formato": "quiz", "fondo": "ink", "hook": "¿Cuánto paga la incapacidad?",
 "portada": {"texto": "Un mes incapacitado con sueldo de $3 millones. Pierdes", "cifra": "$1 millón", "abajo": "Si es enfermedad común"},
 "escenas": [
  {"type": "quiz", "dur": 7.0, "pregunta": "Ganas $3 millones y te incapacitan un mes. ¿Cuánto te pagan?", "opciones": [{"letra": "A", "titulo": "Completo", "detalle": f(S)}, {"letra": "B", "titulo": "Una parte", "detalle": f(p)}], "pide": "Comenta A o B."},
  {"type": "revela", "dur": 5.0, "titulo": "Es la B. En ese mes:", "filas": [["Te pagan", int(p), False], ["Pierdes", int(S - p), True]], "nota": "Nunca menos del salario mínimo."},
  {"type": "pasos", "dur": 6.5, "titulo": "Si te incapacitan:", "pasos": ["Entrégala ya en tu empresa.", "La empresa la cobra, no tú.", "¿Fue por el trabajo? Es el 100 %."]},
  {"type": "cta", "dur": 5.0, "a": "Mándaselo a quien está incapacitado.", "b": "¿Te han pagado menos? Responde sí o no.",
   "supuestos": f"En pesos colombianos, antes de descuentos. Enfermedad común: dos terceras partes del salario los primeros 90 días y la mitad después (Código Sustantivo del Trabajo, artículo 227), nunca menos del mínimo ({f(MIN)} en 2027). {f(S)} x 2/3 = {f(p)}. Los 2 primeros días los paga la empresa; después, la EPS. Algunas empresas pagan completo."}],
 "voz": "ef_dora",
 "narracion": "¿Cuánto te pagan si te incapacitan? Si es enfermedad común, no es el sueldo completo: son dos terceras partes durante los primeros noventa días. Si ganas tres millones, te llegan dos. Eso sí, nunca puede ser menos del salario mínimo. Y si fue por un accidente de trabajo, te pagan el cien por ciento. Entrega la incapacidad en tu empresa: el trámite lo hacen ellos."})
