"""5-ene (seguro de depósitos, quiz/verde, genérico y pesos) y 1-ene 7 p. m. (pensión mínima 2027, recibo/crema)."""
import json, os
O = os.path.dirname(os.path.abspath(__file__))
f = lambda x: "$" + f"{round(x):,}".replace(",", ".")
def sv(k, x): json.dump(x, open(f"{O}/spec_{k}.json", "w"), ensure_ascii=False, indent=1)
# Tope: Resolución 001 de 2026 de Fogafín (20-may-2026): $50.000.000 por persona en cada institución.
def seguro(P, tope, co):
    fuera = P - tope
    # repartido en dos bancos, cada mitad queda por debajo del tope
    assert P / 2 <= tope
    mm = lambda x: f"${x // 1_000_000} millones" if co else f(x)
    print(mm(P), "tope", mm(tope), "sin cubrir", mm(fuera))
    x = {"formato": "quiz", "fondo": "verde", "hook": "¿Y si tu banco quiebra?",
     "portada": {"texto": "Si tu banco quiebra, sin seguro quedan", "cifra": mm(fuera), "abajo": f"De tus {mm(P)}"},
     "escenas": [
      {"type": "quiz", "dur": 7.0, "pregunta": f"Tienes {mm(P)} en un banco y quiebra. ¿Cuánto cubre el seguro?", "opciones": [{"letra": "A", "titulo": "Todo", "detalle": mm(P)}, {"letra": "B", "titulo": "Una parte", "detalle": mm(tope)}], "pide": "Comenta A o B."},
      {"type": "revela", "dur": 5.0, "titulo": "Es la B. De tu plata:", "filas": [["Con seguro", tope, False], ["Sin seguro", fuera, True]], "nota": "El tope es por persona y por banco."},
      {"type": "pasos", "dur": 6.0, "titulo": "Para cubrirla toda:", "pasos": ["Suma lo que tienes en cada banco.", "Reparte lo que pase del tope.", "Confirma que el banco tenga seguro."]},
      {"type": "cta", "dur": 5.0, "a": "Mándaselo a quien tiene todo en un solo banco.", "b": "¿Tienes todo en un solo banco? Responde sí o no.",
       "supuestos": (f"En pesos colombianos. Seguro de depósitos de Fogafín: hasta $50.000.000 por persona en cada institución inscrita, sumando cuentas y CDT (Resolución 001 de 2026). {f(P)} - {f(tope)} = {f(fuera)}. Lo que pasa del tope se reclama en la liquidación, sin garantía de recuperarlo todo. No cubre fondos de inversión ni acciones." if co else
         f"Ejemplo ilustrativo: {f(P)} en un solo banco y un seguro de depósitos con tope de {f(tope)} por persona y por banco: {f(P)} - {f(tope)} = {f(fuera)}. El tope cambia por país: búscalo en la entidad de seguro de depósitos del tuyo. Lo que pasa del tope se reclama en la liquidación.")}]}
    if co:
        x["voz"] = "em_alex"
        x["narracion"] = "Si tu banco quiebra, el seguro no siempre te devuelve todo. En Colombia, Fogafín cubre hasta cincuenta millones por persona en cada banco. Si tienes ochenta en uno solo, treinta quedan sin seguro. La salida es fácil: suma lo que tienes en cada banco, entre cuentas y CDT, y reparte lo que pase del tope. Y confirma que tu banco tenga ese seguro."
    return x
sv("2027-01-05", seguro(80_000, 50_000, False)); sv("2027-01-05-co", seguro(80_000_000, 50_000_000, True))
# Pensión mínima = salario mínimo (Constitución, art. 48). 2026: 1.750.905; 2027: 1.927.746 (Decreto 1985 de 2026). Salud 4 % para mesadas de un mínimo.
S, S0 = 1_927_746, 1_750_905
d, d0 = round(S * .04), round(S0 * .04); n, n0 = S - d, S0 - d0
print("salud", f(d), "neto 2027", f(n), "neto 2026", f(n0), "más", f(n - n0))
sv("2027-01-01-pm", {"formato": "recibo", "fondo": "crema", "hook": "¿Cuánto sube la pensión?",
 "portada": {"texto": "Con la pensión mínima de 2027 te llegan", "cifra": f(n), "abajo": "Ya sin lo de salud"},
 "escenas": [
  {"type": "recibo", "dur": 7.0, "titulo_recibo": "TU MESADA DE ENERO", "lineas": [["Pensión mínima", f(S)], ["Salud 4 %", "-" + f(d)]], "total": ["TE LLEGAN", n], "sello": f"{f(n - n0)} MÁS"},
  {"type": "compara", "dur": 5.0, "titulo": "Lo que te llega al mes:", "filas": [["En 2026", f(n0), False], ["En 2027", f(n), True]], "nota": "Sube sola: no hagas trámites."},
  {"type": "pasos", "dur": 6.0, "titulo": "¿Ganas más del mínimo?", "pasos": ["Tu pensión sube con la inflación.", "El dato sale en enero.", "Compara tu recibo con diciembre."]},
  {"type": "cta", "dur": 5.0, "a": "Mándaselo a un pensionado de tu familia.", "b": "¿Te alcanza la pensión? Responde sí o no.",
   "supuestos": f"En pesos colombianos. Ninguna pensión puede ser menor al salario mínimo (Constitución, artículo 48): {f(S)} en 2027 (Decreto 1985 de 2026) y {f(S0)} en 2026. Descuento de salud del 4 % para mesadas de un salario mínimo: {f(d)}. Las demás suben con la inflación de 2026, que publica el DANE en enero. Sin otros descuentos, como libranzas."}],
 "voz": "em_alex",
 "narracion": "¿Cuánto sube la pensión en dos mil veintisiete? Si recibes la mínima, queda en un millón novecientos veintisiete mil. Le quitan el cuatro por ciento de salud, y te llegan un millón ochocientos cincuenta mil. Son casi ciento setenta mil más que este año, y sube sola, sin trámites. Si ganas más del mínimo, tu pensión sube con la inflación, y ese dato sale en enero."})
