"""Variantes del ganador (salario minimo 2027, 2.395 vistas, 5 compartidos): prestaciones, auxilio de transporte y dia de trabajo. Solo TikTok, pesos, kit v6."""
import json, os
O = os.path.dirname(os.path.abspath(__file__))
f = lambda x: "$" + f"{round(x):,}".replace(",", ".")
def sv(k, x): json.dump(x, open(f"{O}/spec_{k}.json", "w"), ensure_ascii=False, indent=1)
S, A, A0 = 1_927_746, 294_254, 249_095   # Decretos 1985 y 1986 de 2026; auxilio 2026: Decreto 1470 de 2025
B = S + A; prima = B / 2; ces = B; inte = round(ces * .12); tot = 2 * prima + ces + inte
assert B == 2_222_000 and prima == 1_111_000 and inte == 266_640 and tot == 4_710_640
FIN = " Síguenos: esta semana, todo lo que cambia en dos mil veintisiete."
print("prestaciones", f(prima), f(ces), f(inte), f(tot))
sv("2027-01-02-co", {"formato": "recibo", "fondo": "ink", "hook": "Además del sueldo",
 "portada": {"texto": "Con el mínimo de 2027, además del sueldo te deben", "cifra": "$4,7 millones", "abajo": "En primas y cesantías"},
 "escenas": [
  {"type": "recibo", "dur": 7.0, "titulo_recibo": "TE DEBEN EN 2027", "lineas": [["Prima de junio", f(prima)], ["Prima de diciembre", f(prima)], ["Cesantías", f(ces)], ["Intereses", f(inte)]], "total": ["AL AÑO", tot], "sello": "APARTE DEL SUELDO"},
  {"type": "compara", "dur": 5.5, "titulo": "Si trabajas todo el año:", "filas": [["Cada prima", f(prima), False], ["Cesantías, al fondo", f(ces), True]], "nota": "Si entraste después, es proporcional."},
  {"type": "pasos", "dur": 6.0, "titulo": "Las fechas:", "pasos": ["Prima: 30 de junio y 20 de diciembre.", "Intereses: enero de 2028.", "Cesantías: al fondo en febrero."]},
  {"type": "cta", "dur": 5.0, "a": "Mándaselo a quien gana el mínimo.", "b": "¿Te pagan la prima completa? Responde sí o no.",
   "supuestos": f"En pesos colombianos. Salario mínimo más auxilio de transporte de 2027: {f(B)} (Decretos 1985 y 1986 de 2026), trabajando todo el año. Prima: medio mes por semestre (Código Sustantivo del Trabajo, artículo 306). Cesantías: un mes por año; intereses: 12 % anual (Ley 52 de 1975). {f(prima)} x 2 + {f(ces)} + {f(inte)} = {f(tot)}. Sin vacaciones ni dotación."}],
 "voz": "ef_dora",
 "narracion": "Si ganas el mínimo en dos mil veintisiete, además del sueldo te deben cuatro millones setecientos mil pesos en el año. Son dos primas de un millón ciento once mil, en junio y en diciembre. Y dos millones doscientos veintidós mil de cesantías, más sus intereses. Si entraste a mitad de año, te toca la parte proporcional." + FIN})
tope = 2 * S; sube = A - A0; anio = A * 12
assert tope == 3_855_492 and sube == 45_159 and anio == 3_531_048
print("auxilio", f(tope), f(sube), f(anio))
sv("2027-01-03-co", {"formato": "recibo", "fondo": "crema", "hook": "¿Te pagan el transporte?",
 "portada": {"texto": f"Si ganas hasta {f(tope)}, cada mes te deben", "cifra": f(A), "abajo": "De auxilio de transporte"},
 "escenas": [
  {"type": "recibo", "dur": 7.0, "titulo_recibo": "AUXILIO DE TRANSPORTE", "lineas": [["En 2026", f(A0)], ["En 2027", f(A)], ["Sube al mes", f(sube)]], "total": ["AL AÑO", anio], "sello": "HASTA 2 MÍNIMOS"},
  {"type": "compara", "dur": 5.0, "titulo": "¿Te toca? Si ganas:", "filas": [[f"Hasta {f(tope)}", "Sí", True], ["Más de eso", "No", False]], "nota": "El tope son dos salarios mínimos."},
  {"type": "pasos", "dur": 6.0, "titulo": "Revisa tu pago de enero:", "pasos": ["Busca la línea de transporte.", f"Debe decir {f(A)}.", "¿Trabajas en casa? Se llama conectividad."]},
  {"type": "cta", "dur": 5.0, "a": "Mándaselo a quien gana menos de $3,8 millones.", "b": "¿Te lo están pagando? Responde sí o no.",
   "supuestos": f"En pesos colombianos. Auxilio de transporte 2027: {f(A)} al mes para quien gana hasta dos salarios mínimos, {f(tope)} (Decreto 1986 de 2026). En 2026 era {f(A0)}. {f(A)} x 12 = {f(anio)}. Mes completo, con contrato de trabajo. Hay excepciones, como cuando la empresa da el transporte."}],
 "voz": "em_alex",
 "narracion": "Si ganas hasta tres millones ochocientos cincuenta y cinco mil pesos, en dos mil veintisiete te deben el auxilio de transporte: doscientos noventa y cuatro mil pesos cada mes. Son cuarenta y cinco mil más que el año pasado, y más de tres millones y medio en el año. Revisa tu pago de enero. Si trabajas desde casa, se llama conectividad." + FIN})
d, da = S / 30, A / 30; dia = round(d + da)
assert round(d) == 64_258 and round(da) == 9_808 and dia == 74_067
print("dia", f(d), f(da), f(dia))
sv("2027-01-04-co", {"formato": "quiz", "fondo": "verde", "hook": "¿Cuánto vale el día?",
 "portada": {"texto": "En 2027, un día de trabajo se paga mínimo a", "cifra": f(dia), "abajo": "Con el transporte"},
 "escenas": [
  {"type": "quiz", "dur": 7.0, "pregunta": "Pagas a alguien por días en 2027. ¿Cuánto es lo mínimo?", "opciones": [{"letra": "A", "titulo": f(round(d)), "detalle": "solo el salario"}, {"letra": "B", "titulo": f(dia), "detalle": "con transporte"}], "pide": "Comenta A o B."},
  {"type": "revela", "dur": 5.0, "titulo": "Es la B. Por un día:", "filas": [["Solo el salario", round(d), False], ["Con transporte", dia, True]], "nota": "Y aparte, la seguridad social."},
  {"type": "pasos", "dur": 6.0, "titulo": "Si pagas por días:", "pasos": [f"Mínimo {f(dia)} el día.", "Afilia a pensión y riesgos.", "Prima y cesantías, en proporción."]},
  {"type": "cta", "dur": 5.0, "a": "Mándaselo a quien paga o trabaja por días.", "b": "¿Cuánto pagan el día donde vives?",
   "supuestos": f"En pesos colombianos. Salario mínimo 2027 {f(S)} ÷ 30 = {f(round(d))}; auxilio de transporte {f(A)} ÷ 30 = {f(round(da))} (Decretos 1985 y 1986 de 2026): {f(dia)} por jornada completa. Aparte: seguridad social, prima, cesantías y vacaciones en proporción. Algunas guías suman el descanso del domingo y llegan a cerca de $79.000."}],
 "voz": "em_alex",
 "narracion": "¿Cuánto es lo mínimo que se paga por un día de trabajo en dos mil veintisiete? Setenta y cuatro mil pesos. Son sesenta y cuatro mil del salario mínimo, más casi diez mil de transporte. Aplica para la empleada del servicio y para quien trabaja por días. Y aparte van la seguridad social, la prima y las cesantías, en proporción." + FIN})
