"""10-ene 12:00 (descuento del 50 % en multas de transito, recibo/ink), generico y pesos; 5-ene 7 p. m. (SOAT 2027 para motos, recibo/crema)."""
import json, os
O = os.path.dirname(os.path.abspath(__file__))
f = lambda x: "$" + f"{round(x):,}".replace(",", ".")
def sv(k, x): json.dump(x, open(f"{O}/spec_{k}.json", "w"), ensure_ascii=False, indent=1)
FIN = " Síguenos, que mañana hay otra."

# Multa tipo C 2027: prensa la calcula en $671.275 con la UVB de $12.840 (Resolucion 3087 de 2026, MinHacienda). Se redondea a miles porque
# cada autoridad publica su tabla. Descuentos: art. 136 del Codigo Nacional de Transito (Decreto 019 de 2012, art. 205).
def multa(S, co):
    a, b = round(S * .5), round(S * .75)
    print("multa", f(S), "50 %", f(a), "75 %", f(b), "ahorro", f(S - a))
    x = {"formato": "recibo", "fondo": "ink", "hook": "Multa de tránsito: la mitad",
     "portada": {"texto": f"Te pusieron una multa de {f(S)}. Puedes pagar", "cifra": f(a), "abajo": "Si haces esto en 5 días"},
     "escenas": [
      {"type": "recibo", "dur": 7.0, "titulo_recibo": "TU COMPARENDO", "lineas": [["Multa tipo C" if co else "Multa", f(S)], ["Curso y pago", "en 5 días"], ["Descuento", "50 %"]], "total": ["PAGAS", a], "sello": "LA MITAD"},
      {"type": "compara", "dur": 5.0, "titulo": "Si te demoras:", "filas": [["Del día 6 al 20", f(b), False], ["Después", f(S), True]], "nota": "Son días hábiles."},
      {"type": "pasos", "dur": 6.0, "titulo": "Para pagar la mitad:", "pasos": ["Acepta la multa.", "Haz el curso de tránsito.", "Paga en esos 5 días."]},
      {"type": "cta", "dur": 5.0, "a": "Mándaselo a quien maneja todos los días.", "b": "¿Sabías lo del curso? Responde sí o no.",
       "supuestos": ("En pesos colombianos. Multa tipo C de 2027, valor aproximado con la UVB de $12.840; cada autoridad publica su tabla. " if co else "Regla de Colombia; en otros países cambia. Multa de ejemplo. ")
        + "Descuentos con curso: 50 % en los 5 días hábiles siguientes y 25 % hasta el día 20 (Código Nacional de Tránsito, artículo 136). En fotomultas: 11 y 26 días hábiles desde la notificación. No aplica a embriaguez. Si crees que la multa es injusta, puedes impugnarla en vez de aceptarla."}]}
    if co:
        x["voz"] = "em_alex"
        x["narracion"] = "Te pusieron una multa de seiscientos setenta y un mil pesos, y puedes pagar la mitad. Tienes cinco días hábiles para hacer el curso de tránsito y pagar. Si te demoras, hasta el día veinte el descuento baja a veinticinco por ciento. Después, la pagas completa. Si es una fotomulta, son once días desde que te notifican." + FIN
    return x
sv("2027-01-10", multa(600, False)); sv("2027-01-10-co", multa(671_000, True))

# SOAT 2027, tarifas maximas con contribucion ADRES y RUNT (Superfinanciera, Circular Externa 013 de 2026, segun prensa).
S26, S27 = 343_300, 364_700
print("SOAT alza", f(S27 - S26), round((S27 / S26 - 1) * 100, 2), "%")
sv("2027-01-05-pm", {"formato": "recibo", "fondo": "crema", "hook": "SOAT 2027 para motos",
 "portada": {"texto": "El SOAT de tu moto en 2027 cuesta máximo", "cifra": f(S27), "abajo": "Motos de 100 a 200 c.c."},
 "escenas": [
  {"type": "recibo", "dur": 7.0, "titulo_recibo": "SOAT · 100 A 200 C.C.", "lineas": [["En 2026", f(S26)], ["Alza", f(S27 - S26)]], "total": ["MÁXIMO", S27], "sello": "NI UN PESO MÁS"},
  {"type": "compara", "dur": 5.0, "titulo": "Otras motos, máximo:", "filas": [["Menos de 100 c.c.", f(272_200), False], ["Más de 200 c.c.", f(787_600), True]], "nota": "Ya incluye todo."},
  {"type": "pasos", "dur": 6.0, "titulo": "Antes de pagar:", "pasos": ["Mira el cilindraje en tu tarjeta.", "Compara con el tope.", "¿Te piden más? No pagues."]},
  {"type": "cta", "dur": 5.0, "a": "Mándaselo a quien tiene moto.", "b": "¿Cuánto te cobraron? Responde con el número.",
   "supuestos": "En pesos colombianos. Tarifas máximas del SOAT desde el 1 de enero de 2027 para un año (Superfinanciera, Circular Externa 013 de 2026). Incluyen la contribución a la ADRES y la tasa del RUNT. Motos de 100 a 200 c.c.: $343.300 en 2026 y $364.700 en 2027, 6,2 % más. Ciclomotores, motocarros y carros tienen otros valores."}],
 "voz": "em_alex",
 "narracion": "El SOAT de tu moto en dos mil veintisiete cuesta máximo trescientos sesenta y cuatro mil setecientos pesos, si es de cien a doscientos centímetros cúbicos. Son veintiún mil pesos más que el año pasado. Ese precio ya incluye todo: ni trámite ni comisión. Mira el cilindraje en tu tarjeta de propiedad y compara. Si te piden más, no pagues." + FIN})
