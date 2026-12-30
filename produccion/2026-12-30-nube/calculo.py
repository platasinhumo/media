"""8-ene (deposito de arriendo prohibido, recibo/verde), generico y pesos; 3-ene 7 p. m. (pagar un credito antes, recibo/verde)."""
import json, os
O = os.path.dirname(os.path.abspath(__file__))
f = lambda x: "$" + f"{round(x):,}".replace(",", ".")
def sv(k, x): json.dump(x, open(f"{O}/spec_{k}.json", "w"), ensure_ascii=False, indent=1)
FIN = " Síguenos, que mañana hay otra."

# Ley 820 de 2003, art. 16: en vivienda urbana no se pueden exigir depositos en dinero ni cauciones reales.
def dep(A, co):
    print("arriendo", f(A), "con deposito", f(2 * A))
    x = {"formato": "recibo", "fondo": "verde", "hook": "¿Te piden depósito?",
     "portada": {"texto": "Te piden depósito para arrendar. No debes", "cifra": f(A), "abajo": "La ley lo prohíbe"},
     "escenas": [
      {"type": "recibo", "dur": 7.0, "titulo_recibo": "PARA ENTREGARTE LA CASA", "lineas": [["Primer mes", f(A)], ["Depósito", f(A)]], "total": ["TE PIDEN", 2 * A], "sello": "DEPÓSITO PROHIBIDO"},
      {"type": "compara", "dur": 5.0, "titulo": "Lo que pagas al entrar:", "filas": [["Con depósito", f(2 * A), True], ["Como dice la ley", f(A), False]], "nota": "Vale para vivienda, no para locales."},
      {"type": "pasos", "dur": 6.5, "titulo": "Si te lo piden:", "pasos": ["Muestra la Ley 820, artículo 16.", "Ofrece codeudor o seguro de arriendo.", "¿Insisten? Pregunta en la alcaldía."]},
      {"type": "cta", "dur": 5.0, "a": "Mándaselo a quien busca arriendo.", "b": "¿Te han pedido depósito? Responde sí o no.",
       "supuestos": ("En pesos colombianos. " if co else "Regla de Colombia; en otros países cambia. ") + f"Arriendo de ejemplo: {f(A)} al mes y un mes de depósito. En arriendo de vivienda urbana no se pueden exigir depósitos en dinero para garantizar el contrato (Ley 820 de 2003, artículo 16). La garantía de los servicios públicos tiene regla aparte (artículo 15)."}]}
    if co:
        x["voz"] = "em_alex"
        x["narracion"] = "¿Te piden depósito para arrendar? No lo debes: la ley lo prohíbe. Si el arriendo vale un millón doscientos mil, muchos te piden el doble para entregarte la casa. En Colombia, en vivienda, no te pueden exigir ese depósito en plata. Muestra la Ley ochocientos veinte, artículo dieciséis, y ofrece un codeudor o un seguro de arriendo." + FIN
    return x
sv("2027-01-08", dep(1_200, False)); sv("2027-01-08-co", dep(1_200_000, True))

# Ley 1555 de 2012: pago anticipado sin penalizacion (saldo menor a 880 salarios minimos; no hipotecarios).
P, i, n, k = 8_000_000, 0.018, 36, 12
c = P * i / (1 - (1 + i) ** -n)
s = P
for _ in range(k): s = s * (1 + i) - c
s = round(s); falta = round(c * (n - k)); ah = falta - s
assert abs(s - c * (1 - (1 + i) ** -(n - k)) / i) < 1
tope = 880 * 1_927_746
print("prepago cuota", f(c), "saldo", f(s), "faltan", f(falta), "ahorro", f(ah), "tope", f(tope))
sv("2027-01-03-pm", {"formato": "recibo", "fondo": "verde", "hook": "¿Pagar el crédito antes?",
 "portada": {"texto": "Pagas tu préstamo antes de tiempo. La multa es de", "cifra": "$0", "abajo": "Y te ahorras intereses"},
 "escenas": [
  {"type": "recibo", "dur": 7.0, "titulo_recibo": "PAGAR ANTES", "lineas": [["24 cuotas que faltan", f(falta)], ["Saldo a hoy", f(s)], ["Multa", "$0"]], "total": ["AHORRAS", ah], "sello": "SIN MULTA"},
  {"type": "compara", "dur": 5.0, "titulo": "Para salir de la deuda:", "filas": [["Cuota a cuota", f(falta), True], ["Todo hoy", f(s), False]], "nota": "La ley prohíbe cobrarte multa."},
  {"type": "pasos", "dur": 6.0, "titulo": "Antes de pagar:", "pasos": ["Pide tu saldo total a hoy.", "¿Pagas una parte? Baja el plazo.", "Al terminar, pide paz y salvo."]},
  {"type": "cta", "dur": 5.0, "a": "Mándaselo a quien tiene un préstamo.", "b": "¿Has pagado uno antes? Responde sí o no.",
   "supuestos": f"En pesos colombianos. Ejemplo ilustrativo: {f(P)} a 36 cuotas al 1,8 % mensual, 12 pagadas, cuota de {f(c)}, sin seguros. Pago anticipado sin penalización en créditos de entidades financieras con saldo menor a 880 salarios mínimos (Ley 1555 de 2012). Esa ley no cubre créditos hipotecarios. No gastes en esto tu fondo de emergencia."}],
 "voz": "em_alex",
 "narracion": "Si pagas tu préstamo antes de tiempo, la multa es cero. En Colombia la ley le prohíbe al banco cobrarte por eso. Mira este ejemplo: te faltan veinticuatro cuotas, y si pagas el saldo hoy, te ahorras más de un millón en intereses. Y si solo puedes pagar una parte, pide que te bajen el plazo, no la cuota." + FIN})
