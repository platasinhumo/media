"""1-ene (reto de las 52 semanas, quiz/ink, genérico y pesos) y 28-dic 7 p. m. (4x1000, recibo/verde)."""
import json, os
O = os.path.dirname(os.path.abspath(__file__))
f = lambda x: "$" + f"{round(x):,}".replace(",", ".")
def sv(k, x): json.dump(x, open(f"{O}/spec_{k}.json", "w"), ensure_ascii=False, indent=1)
def reto(u, co):
    T = sum(u * s for s in range(1, 53)); ult = sum(u * s for s in range(49, 53)); pri = sum(u * s for s in range(1, 5))
    par = f(T / 52) if co else "$26,50"  # 1.378 / 52 = 26,5
    assert T / 52 == 26.5 * u
    fijo = 52 * u * 10
    print(f(T), "últimas 4", f(ult), "primeras 4", f(pri), "parejo", f(T / 52))
    x = {"formato": "quiz", "fondo": "ink", "hook": "El reto de las 52 semanas",
     "portada": {"texto": f"Empiezas con {f(u)} y en un año juntas", "cifra": f(T), "abajo": "El reto de las 52 semanas"},
     "escenas": [
      {"type": "quiz", "dur": 7.0, "pregunta": f"Semana 1 guardas {f(u)}. Cada semana, {f(u)} más. ¿Cuánto juntas?", "opciones": [{"letra": "A", "titulo": f(fijo), "detalle": "en un año"}, {"letra": "B", "titulo": f(T), "detalle": "en un año"}], "pide": "Comenta A o B."},
      {"type": "revela", "dur": 5.0, "titulo": "Es la B. Pero ojo:", "filas": [["Primeras 4 semanas", pri, False], ["Últimas 4 semanas", ult, True]], "nota": "Lo más duro cae en diciembre."},
      {"type": "pasos", "dur": 6.0, "titulo": "Para no abandonarlo:", "pasos": [f"Hazlo al revés: empieza con {f(52 * u)}.", f"O guarda parejo: {par} por semana.", "Prográmalo el día de pago."]},
      {"type": "cta", "dur": 5.0, "a": "Mándaselo a quien lo haría contigo.", "b": "¿Con cuánto empiezas tú? Responde con el número.",
       "supuestos": ("En pesos colombianos. " if co else "") + f"Semana 1: {f(u)}; semana 2: {f(2 * u)}; así hasta la semana 52: {f(52 * u)}. Suma: {f(T)}. Las últimas 4 semanas suman {f(ult)} y las primeras 4, {f(pri)}. Parejo: {f(T)} ÷ 52 = {par} por semana. Sin rendimientos ni inflación."}]}
    if co:
        x["voz"] = "ef_dora"
        x["narracion"] = "Empiezas guardando mil pesos, y en un año juntas un millón trescientos setenta y ocho mil. Es el reto de las cincuenta y dos semanas: cada semana guardas mil más que la anterior. El problema es que lo más duro te cae en diciembre. Por eso, hazlo al revés: empieza con cincuenta y dos mil y ve bajando. Así diciembre te sale casi gratis."
    return x
sv("2027-01-01", reto(1, False)); sv("2027-01-01-co", reto(1000, True))
M = 3_000_000; g = M * 4 / 1000; UVT = 52_374
print("4x1000 al mes", f(g), "año", f(g * 12), "tope 350 UVT", f(350 * UVT))
assert 350 * UVT == 18_330_900
sv("2026-12-28-pm", {"formato": "recibo", "fondo": "verde", "hook": "¿Cómo quitar el 4x1000?",
 "portada": {"texto": "El 4x1000 te quita al año", "cifra": f(g * 12), "abajo": "Y puedes pedir que no"},
 "escenas": [
  {"type": "recibo", "dur": 7.0, "titulo_recibo": "TU CUENTA DE AHORROS", "lineas": [["Sacas al mes", f(M)], ["4x1000", f(g)], ["Meses", "x 12"]], "total": ["AL AÑO", int(g * 12)], "sello": "LO PUEDES EVITAR"},
  {"type": "compara", "dur": 5.0, "titulo": "Lo que pagas al año:", "filas": [["Cuenta sin marcar", f(g * 12), True], ["Cuenta exenta", "$0", False]], "nota": "Hasta $18,3 millones al mes."},
  {"type": "pasos", "dur": 6.0, "titulo": "Pídelo en tu banco:", "pasos": ["Pregunta si tu cuenta está exenta.", "Si no, pide que la marquen.", "Saca la plata desde esa cuenta."]},
  {"type": "cta", "dur": 5.0, "a": "Mándaselo a quien recibe su pensión o sueldo en el banco.", "b": "¿Tu cuenta está exenta? Responde sí o no.",
   "supuestos": f"En pesos colombianos. Gravamen de 4 por cada 1.000 sobre retiros y transferencias. {f(M)} x 0,004 = {f(g)} al mes. Exención para cuentas de ahorro de personas naturales: hasta 350 UVT al mes (Estatuto Tributario, artículo 879), {f(350 * UVT)} con la UVT de 2026 ({f(UVT)}). No aplica a cuentas corrientes ni de varios titulares. En la práctica se marca una sola cuenta por persona; confirma con tu banco."}],
 "voz": "ef_dora",
 "narracion": "El cuatro por mil te puede estar quitando ciento cuarenta y cuatro mil al año. Es lo que pagas si cada mes sacas tres millones de una cuenta que no está exenta. Y se puede evitar. Llama a tu banco y pregunta si tu cuenta de ahorros está exenta. Si no lo está, pide que la marquen. Después, saca la plata siempre desde esa cuenta."})
