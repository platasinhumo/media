"""2-ene (gota a gota, recibo/verde, genérico y pesos) y 29-dic 7 p. m. (reportado en centrales de riesgo, quiz/crema)."""
import json, os
O = os.path.dirname(os.path.abspath(__file__))
f = lambda x: "$" + f"{round(x):,}".replace(",", ".")
def sv(k, x): json.dump(x, open(f"{O}/spec_{k}.json", "w"), ensure_ascii=False, indent=1)
def gota(P, co):
    q = P * 4 / 100; T = q * 30; i = T - P; banco = P * 0.02
    assert abs(i / P - 0.20) < 1e-9 and abs(i / banco - 10) < 1e-9
    a, b = 0.0, 1.0  # tasa diaria real: se devuelve plata desde el primer día
    for _ in range(200):
        m = (a + b) / 2
        if q * (1 - (1 + m) ** -30) / m > P: a = m
        else: b = m
    print(f(P), "cuota", f(q), "total", f(T), "interés", f(i), "banco", f(banco), "diaria %.3f%%" % (a * 100), "mensual real %.1f%%" % (((1 + a) ** 30 - 1) * 100))
    x = {"formato": "recibo", "fondo": "verde", "hook": "El gota a gota, en cuentas",
     "portada": {"texto": "El gota a gota te cobra en un mes", "cifra": f(i), "abajo": f"Por prestarte {f(P)}"},
     "escenas": [
      {"type": "recibo", "dur": 7.0, "titulo_recibo": "GOTA A GOTA", "lineas": [["Te prestan", f(P)], ["Pagas cada día", f(q)], ["Días", "x 30"]], "total": ["PAGAS", int(T)], "sello": "20 % EN UN MES"},
      {"type": "compara", "dur": 5.0, "titulo": "Lo que cuesta un mes:", "filas": [["Gota a gota", f(i), True], ["Crédito al 2 %", f(banco), False]], "nota": "Diez veces más caro."},
      {"type": "pasos", "dur": 6.0, "titulo": "Antes de aceptarlo:", "pasos": ["Pregunta en una cooperativa.", "Pide más plazo a quien le debes.", "¿Te amenazan? Llama al 165." if co else "¿Te amenazan? Denuncia."]},
      {"type": "cta", "dur": 5.0, "a": "Mándaselo a quien está pensando en pedirlo.", "b": "¿Te han ofrecido un gota a gota? Responde sí o no.",
       "supuestos": ("En pesos colombianos. " if co else "") + f"Ejemplo ilustrativo: préstamo informal de {f(P)} con 30 pagos diarios de {f(q)} = {f(T)}; {f(i)} de más, 20 % de lo prestado. Crédito formal al 2 % mensual (26,8 % efectivo anual), un solo pago al mes: {f(banco)}. Sin seguros ni comisiones. Las condiciones del préstamo informal varían." + (" Línea 165: Gaula de la Policía, contra la extorsión." if co else "")}]}
    if co:
        x["voz"] = "em_alex"
        x["narracion"] = "Te prestan un millón hoy, sin papeles, y parece un favor. Pero pagas cuarenta mil cada día, y en un mes devolviste un millón doscientos mil. Son doscientos mil de más: diez veces lo que cuesta un crédito al dos por ciento. Antes de aceptar, pregunta en una cooperativa, o pide más plazo. Y si te amenazan, llama al ciento sesenta y cinco."
    return x
sv("2027-01-02", gota(1000, False)); sv("2027-01-02-co", gota(1_000_000, True))
rep = lambda meses: min(2 * meses, 48)  # Ley 2157 de 2021, art. 3: doble de la mora, máximo 4 años desde el pago
assert rep(6) == 12 and rep(24) == 48 and rep(36) == 48
sv("2026-12-29-pm", {"formato": "quiz", "fondo": "crema", "hook": "¿Cuánto dura el reporte?",
 "portada": {"texto": "Ya pagaste y sigues reportado", "cifra": "1 año", "abajo": "En centrales de riesgo"},
 "escenas": [
  {"type": "quiz", "dur": 7.0, "pregunta": "Te atrasaste 6 meses y ya pagaste. ¿Sigues reportado?", "opciones": [{"letra": "A", "titulo": "No, se borra", "detalle": "al pagar"}, {"letra": "B", "titulo": "Sí, 1 año", "detalle": "más"}], "pide": "Comenta A o B."},
  {"type": "revela", "dur": 5.0, "titulo": "Es la B: el doble.", "filas": [["Atraso: 6 meses", "1 año", False], ["Atraso: 2 años o más", "4 años", True]], "nota": "Es el máximo."},
  {"type": "pasos", "dur": 6.0, "titulo": "Si ya pagaste:", "pasos": ["Guarda el paz y salvo.", "Consulta tu reporte y mira la fecha.", "Si el plazo ya pasó, reclama."]},
  {"type": "cta", "dur": 5.0, "a": "Mándaselo a quien ya pagó y sigue reportado.", "b": "¿Te han reportado alguna vez? Responde sí o no.",
   "supuestos": "Colombia. Ley 1266 de 2008, artículo 13, modificado por la Ley 2157 de 2021: el dato negativo dura el doble del tiempo de la mora, máximo 4 años desde que pagas la deuda. 6 meses x 2 = 12 meses; 24 meses x 2 = 48 meses. Si la deuda no se ha pagado, aplican otros plazos."}],
 "voz": "em_alex",
 "narracion": "Ya pagaste la deuda y sigues reportado. No es un error: en Colombia, el reporte dura el doble del tiempo que te atrasaste. Si fueron seis meses, sigues un año más. Si fueron dos años o más, son cuatro, y ese es el máximo. Se cuenta desde el día que pagas. Guarda tu paz y salvo, y si el plazo ya pasó, reclama."})
