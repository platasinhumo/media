"""29-dic (codeudor, recibo/ink, genérico y pesos) y 25-dic 7 p. m. (intereses a las cesantías, quiz/verde)."""
import json, os
O = os.path.dirname(os.path.abspath(__file__))
def pmt(p,i,n): return p*i/(1-(1+i)**-n)
def vp(c,i,n): return c*(1-(1+i)**-n)/i
f = lambda x: "$" + f"{round(x):,}".replace(",", ".")
def sv(k, x): json.dump(x, open(f"{O}/spec_{k}.json", "w"), ensure_ascii=False, indent=1)
def codeudor(p, pesos):
    c = pmt(p, .018, 36); s = vp(c, .018, 24)
    print(f(p), "cuota", f(c), "saldo tras 12", f(s), "EA", 1.018**12-1)
    x = {"formato": "recibo", "fondo": "ink", "hook": "Firmaste como codeudor",
     "portada": {"texto": "Fuiste codeudor y ahora debes", "cifra": f"${s/1e6:.1f} millones".replace(".", ",") if pesos else f(s), "abajo": "sin recibir un peso" if pesos else "sin recibir nada"},
     "escenas": [
      {"type": "recibo", "dur": 7.0, "titulo_recibo": "PRÉSTAMO DE TU HIJO", "lineas": [["Le prestan", f(p)], ["Cuotas pagadas", "12 de 36"], ["Dejó de pagar", "mes 13"]], "total": ["TÚ DEBES", round(s)], "sello": "ERES CODEUDOR"},
      {"type": "compara", "dur": 5.0, "titulo": "Lo que firmaste:", "filas": [["Recibiste", "$0", False], ["Te pueden cobrar", f(s), True]], "nota": "Más los intereses de mora."},
      {"type": "pasos", "dur": 6.0, "titulo": "Antes de firmar:", "pasos": ["Mira si tú podrías pagarlo.", "Pide copia de lo que firmas.", "Revisa cada mes si pagó."]},
      {"type": "cta", "dur": 5.0, "a": "Mándaselo a quien le pidieron la firma.", "b": "¿Has sido codeudor de alguien? Responde sí o no.",
       "supuestos": ("En pesos colombianos. " if pesos else "") + f"Préstamo de {f(p)} al 1,8 % mensual (23,9 % efectivo anual) a 36 cuotas de {f(c)}. Tras 12 cuotas pagadas el saldo es {f(s)}, sin mora, seguros ni gastos de cobranza. El codeudor solidario responde por la deuda completa; lee tu contrato, las reglas cambian por {'entidad' if pesos else 'país'}. Tasa ilustrativa."}]}
    if pesos:
        x["voz"] = "ef_dora"
        x["narracion"] = "Si firmas como codeudor, esa deuda también es tuya. Tu hijo saca un préstamo de doce millones a treinta y seis cuotas. Paga doce y no puede más. El banco te puede cobrar a ti los casi nueve millones que faltan, más la mora, aunque no recibiste un peso. Antes de firmar, pregúntate si tú podrías pagarlo."
    return x
sv("2026-12-29", codeudor(3000, False)); sv("2026-12-29-co", codeudor(12e6, True))
# Intereses a las cesantías = cesantías x días x 12 % / 360 (Ley 52 de 1975); cesantías = salario x días / 360
S = 4e6; g = lambda d: (S*d/360)*d*.12/360
print("cesantías intereses", f(g(360)), f(g(180)))
sv("2026-12-25-pm", {"formato": "quiz", "fondo": "verde", "hook": "Intereses a las cesantías",
 "portada": {"texto": "En enero tu empresa te debe pagar", "cifra": f(g(360)), "abajo": "si ganas $4 millones"},
 "escenas": [
  {"type": "quiz", "dur": 7.0, "pregunta": "Ganas $4 millones y entraste en julio. ¿Cuánto te pagan?", "opciones": [{"letra": "A", "titulo": "$240.000", "detalle": "la mitad"}, {"letra": "B", "titulo": f(g(180)), "detalle": "la cuarta parte"}], "pide": "Comenta A o B."},
  {"type": "revela", "dur": 5.0, "titulo": "Te pagan de intereses:", "filas": [["Todo el año", round(g(360)), False], ["B · desde julio", round(g(180)), True]], "nota": "Medio año paga la cuarta parte."},
  {"type": "pasos", "dur": 6.0, "titulo": "En enero revisa:", "pasos": ["Plazo: 31 de enero.", "Que llegue a tu cuenta.", "Si no llega, reclama por escrito."]},
  {"type": "cta", "dur": 5.0, "a": "Mándaselo a quien trabaja con contrato.", "b": "¿Tu empresa te los paga a tiempo? Responde sí o no.",
   "supuestos": "En pesos colombianos. Intereses a las cesantías: 12 % anual sobre las cesantías, proporcional a los días (Ley 52 de 1975), a más tardar el 31 de enero. Salario de $4.000.000. Año completo: cesantías $4.000.000, intereses $480.000. Del 1 de julio al 31 de diciembre: cesantías $2.000.000 x 12 % x 180/360 = $120.000. No aplica a salario integral."}],
 "voz": "em_alex",
 "narracion": "En enero tu empresa te tiene que pagar los intereses de tus cesantías. Son el doce por ciento al año. Si ganas cuatro millones y trabajaste todo el año, son cuatrocientos ochenta mil. Pero si entraste en julio no es la mitad: son ciento veinte mil. El plazo es el treinta y uno de enero. Si no llega, reclama."})
