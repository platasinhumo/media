"""31-dic (cuesta de enero, recibo/crema, genérico y pesos) y 27-dic 7 p. m. (embargo de la pensión, quiz/ink)."""
import json, os
O = os.path.dirname(os.path.abspath(__file__))
f = lambda x: "$" + f"{round(x):,}".replace(",", ".")
def sv(k, x): json.dump(x, open(f"{O}/spec_{k}.json", "w"), ensure_ascii=False, indent=1)
def enero(mat, uti, imp, co):
    T = mat + uti + imp; i, n = .02, 12
    c = T * i / (1 - (1 + i) ** -n); tot = c * n
    print(f(T), "cuota", f(c), "total", f(tot), "intereses", f(tot - T), "guardar al mes", f(T / 12), "EA", (1 + i) ** 12 - 1)
    x = {"formato": "recibo", "fondo": "crema", "hook": "Lo que te cobra enero",
     "portada": {"texto": "Enero te va a cobrar", "cifra": "$2 millones" if co else f(T), "abajo": "Prepárate desde hoy"},
     "escenas": [
      {"type": "recibo", "dur": 7.0, "titulo_recibo": "CUENTA DE ENERO", "lineas": [["Matrícula", f(mat)], ["Útiles", f(uti)], ["Impuesto de la casa", f(imp)]], "total": ["TOTAL", T], "sello": "TODO EN UN MES"},
      {"type": "compara", "dur": 5.0, "titulo": "¿Cómo lo pagas?", "filas": [["Tarjeta, 12 cuotas", f(tot), True], ["Con lo ahorrado", f(T), False]], "nota": f"La tarjeta cuesta {f(tot - T)} más."},
      {"type": "pasos", "dur": 6.0, "titulo": "Para no endeudarte:", "pasos": ["Paga primero lo que da descuento.", "Reutiliza los útiles que sirvan.", f"Guarda {f(T / 12)} al mes para 2028."]},
      {"type": "cta", "dur": 5.0, "a": "Mándaselo a quien paga matrícula en enero.", "b": "¿Cuánto te cuesta enero? Responde con el número.",
       "supuestos": ("En pesos colombianos. " if co else "") + f"Ejemplo: matrícula {f(mat)}, útiles {f(uti)} e impuesto de la casa {f(imp)}. Con tarjeta a 12 cuotas fijas de {f(c)} al 2 % mensual (26,8 % efectivo anual): {f(tot)}. Sin seguros ni cuota de manejo. Guardar {f(T)} en 12 meses: {f(T / 12)} al mes, sin rendimientos. Cifras y tasa ilustrativas."}]}
    if co:
        x["voz"] = "ef_dora"
        x["narracion"] = "Enero te cobra todo junto: la matrícula, los útiles y el impuesto de la casa. En este ejemplo son dos millones en un solo mes. Si lo pasas a la tarjeta a doce cuotas, pagas casi doscientos setenta mil más. Paga primero lo que tenga descuento, y desde ahora guarda un poco cada mes, para que el otro enero no te coja sin plata."
    return x
sv("2026-12-31", enero(450, 225, 325, False)); sv("2026-12-31-co", enero(900_000, 450_000, 650_000, True))
P = 2_000_000
print("pensión", f(P), "tope 50 %", f(P * .5))
sv("2026-12-27-pm", {"formato": "quiz", "fondo": "ink", "hook": "¿Te embargan la pensión?",
 "portada": {"texto": "Por una tarjeta, de tu pensión te embargan", "cifra": "$0", "abajo": "Pero hay dos excepciones"},
 "escenas": [
  {"type": "quiz", "dur": 7.0, "pregunta": "Debes la tarjeta del banco. ¿Pueden embargar tu pensión?", "opciones": [{"letra": "A", "titulo": "Sí, la mitad", "detalle": "$1.000.000"}, {"letra": "B", "titulo": "No, nada", "detalle": "$0"}], "pide": "Comenta A o B."},
  {"type": "revela", "dur": 5.0, "titulo": "De $2 millones, hasta:", "filas": [["B · Banco o tarjeta", 0, True], ["Cooperativa o alimentos", P // 2, False]], "nota": "Esas son las dos excepciones."},
  {"type": "pasos", "dur": 6.0, "titulo": "Si te la embargan:", "pasos": ["Pide copia de la orden.", "Mira quién te cobra.", "Busca un consultorio jurídico gratis."]},
  {"type": "cta", "dur": 5.0, "a": "Mándaselo a un pensionado.", "b": "¿Sabías esto? Responde sí o no.",
   "supuestos": "En Colombia, en pesos. Las pensiones son inembargables, salvo por pensiones alimenticias o créditos a favor de cooperativas (Ley 100 de 1993, artículo 134), hasta el 50 % (Código Sustantivo del Trabajo, artículo 344). Ejemplo: pensión de $2.000.000. La deuda no se borra: sigue con intereses y pueden perseguir otros bienes."}],
 "voz": "em_alex",
 "narracion": "¿Te pueden embargar la pensión por deberle al banco? En Colombia, no. Si debes la tarjeta, de tu pensión no te pueden embargar nada. Hay dos excepciones: las cooperativas y la cuota de alimentos. Ahí te pueden quitar hasta la mitad. Pero ojo: la deuda sigue creciendo, y sí pueden ir por otros bienes. Si te la embargan, pide copia de la orden."})
