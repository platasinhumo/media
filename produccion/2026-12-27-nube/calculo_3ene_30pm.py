"""3-ene (prestarle plata a un familiar, quiz/crema, genérico y pesos) y 30-dic 7 p. m. (salario mínimo 2027, recibo/ink)."""
import json, os
O = os.path.dirname(os.path.abspath(__file__))
f = lambda x: "$" + f"{round(x):,}".replace(",", ".")
def sv(k, x): json.dump(x, open(f"{O}/spec_{k}.json", "w"), ensure_ascii=False, indent=1)
def familia(P, co):
    T = P * 1.09 ** 2; g = T - P
    print(f(P), "CDT 2 años", f(T), "dejado de ganar", f(g))
    donde = "En un CDT" if co else "A plazo fijo"
    x = {"formato": "quiz", "fondo": "crema", "hook": "¿Le prestas a un familiar?",
     "portada": {"texto": "Prestarle a la familia te costó", "cifra": f(g), "abajo": "Y te pagó completo"},
     "escenas": [
      {"type": "quiz", "dur": 7.0, "pregunta": f"Prestas {f(P)} sin interés. Te los devuelve en 2 años. ¿Perdiste?", "opciones": [{"letra": "A", "titulo": "No, nada", "detalle": "pagó completo"}, {"letra": "B", "titulo": f"Sí, {f(g)}", "detalle": "sin notarlo"}], "pide": "Comenta A o B."},
      {"type": "revela", "dur": 5.0, "titulo": "Es la B. En 2 años:", "filas": [["Tu familiar devuelve", int(P), False], [f"{donde} al 9 %", int(round(T)), True]], "nota": "Ayudar vale, pero cuesta."},
      {"type": "pasos", "dur": 6.0, "titulo": "Si vas a prestar:", "pasos": ["Presta solo lo que no necesitas.", "Escribe monto, fecha y firma.", "Pacta una cuota fija al mes."]},
      {"type": "cta", "dur": 5.0, "a": "Mándaselo a quien siempre le presta a todos.", "b": "¿Te han quedado debiendo? Responde sí o no.",
       "supuestos": ("En pesos colombianos. " if co else "") + f"Ejemplo ilustrativo: {f(P)} prestados sin interés y devueltos en un solo pago a los 2 años. Alternativa: {'CDT' if co else 'plazo fijo'} al 9 % efectivo anual, renovado un año: {f(P)} x 1,09 x 1,09 = {f(T)}; diferencia {f(g)}. Sin impuestos ni inflación. Si te pagan por cuotas, la diferencia es menor."}]}
    if co:
        x["voz"] = "ef_dora"
        x["narracion"] = "Le prestaste dos millones a un familiar, te los devolvió completos a los dos años, y aun así perdiste. En un CDT al nueve por ciento, esa plata sería hoy dos millones trescientos setenta y seis mil. Ayudar está bien, pero cuesta. Presta solo lo que no necesitas, escribe el monto y la fecha, y pacta una cuota fija cada mes."
    return x
sv("2027-01-03", familia(2000, False)); sv("2027-01-03-co", familia(2_000_000, True))
# Decretos 1985 y 1986 de 2026 (prensa: El Colombiano, El País, El Tiempo, ABC Economía). 2026: 1.750.905 + 249.095.
S, A, S0, A0 = 1_927_746, 294_254, 1_750_905, 249_095
assert S + A == 2_222_000 and S0 + A0 == 2_000_000 and abs(S / S0 - 1.101) < 1e-5
d = round(S * .08); n = S + A - d; n0 = S0 + A0 - round(S0 * .08)
print("descuento", f(d), "neto 2027", f(n), "neto 2026", f(n0), "más", f(n - n0))
sv("2026-12-30-pm", {"formato": "recibo", "fondo": "ink", "hook": "Salario mínimo 2027",
 "portada": {"texto": "Con el mínimo de 2027 te llegan", "cifra": f(n), "abajo": "Ya con los descuentos"},
 "escenas": [
  {"type": "recibo", "dur": 7.0, "titulo_recibo": "TU PAGO DEL MES", "lineas": [["Sueldo", f(S)], ["Transporte", f(A)], ["Salud y pensión", "-" + f(d)]], "total": ["TE LLEGAN", n], "sello": "DESDE ENERO"},
  {"type": "compara", "dur": 5.0, "titulo": "Lo que te llega al mes:", "filas": [["En 2026", f(n0), False], ["En 2027", f(n), True]], "nota": f"Son {f(n - n0)} más."},
  {"type": "pasos", "dur": 6.0, "titulo": "Revisa tu pago de enero:", "pasos": [f"El sueldo: {f(S)}.", f"El transporte: {f(A)}.", "¿Falta algo? Pregunta en nómina."]},
  {"type": "cta", "dur": 5.0, "a": "Mándaselo a quien gana el mínimo.", "b": "¿Te alcanza con eso? Responde sí o no.",
   "supuestos": f"En pesos colombianos. Decretos 1985 y 1986 de diciembre de 2026: salario mínimo {f(S)} y auxilio de transporte {f(A)}, desde el 1 de enero de 2027. Descuentos del trabajador: 4 % de salud y 4 % de pensión sobre el sueldo = {f(d)}. Mes completo, sin horas extra ni otros descuentos. El auxilio es para quien gana hasta 2 salarios mínimos y cumple los requisitos."}],
 "voz": "ef_dora",
 "narracion": "Si ganas el mínimo, en enero no te llegan dos millones doscientos veintidós mil. Esa es la suma del sueldo y el transporte, pero falta el descuento de salud y pensión. A tu bolsillo llegan dos millones sesenta y siete mil. Son unos doscientos ocho mil más que este año. Cuando te paguen, revisa el sueldo y el transporte por separado."})
