"""30-dic (cuánto duran los ahorros sacando una suma fija, quiz/verde, genérico y pesos) y 26-dic 7 p. m. (arriendo 2027, recibo/crema)."""
import json, os
O = os.path.dirname(os.path.abspath(__file__))
f = lambda x: "$" + f"{round(x):,}".replace(",", ".")
def sv(k, x): json.dump(x, open(f"{O}/spec_{k}.json", "w"), ensure_ascii=False, indent=1)
def meses(p, r, ea):
    i, n = (1 + ea) ** (1 / 12) - 1, 0
    while p * (1 + i) >= r:
        p = p * (1 + i) - r; n += 1
    return n, p
def dura(p, r, co):
    n, resto = meses(p, r, .09); base = p // r
    print(f(p), "en casa", base, "meses;", "al 9 % EA", n, "meses =", n // 12, "años y", n % 12, "meses; retirado", f(n * r), "sobra", f(resto), "diferencia años", (n - base) / 12)
    assert (n // 12, base // 12) == (14, 8) and (n - base) // 12 == 6
    P, R = ("$100 millones", "$1 millón") if co else (f(p), f(r))
    x = {"formato": "quiz", "fondo": "verde", "hook": "¿Cuánto dura tu ahorro?",
     "portada": {"texto": "Guardar tus ahorros en casa te quita", "cifra": "6 años", "abajo": "de plata para vivir"},
     "escenas": [
      {"type": "quiz", "dur": 7.0, "pregunta": f"{P} al 9 % anual, sacando {R} al mes:", "opciones": [{"letra": "A", "titulo": "8 años", "detalle": "como en casa"}, {"letra": "B", "titulo": "14 años", "detalle": "6 años más"}], "pide": "Comenta A o B."},
      {"type": "revela", "dur": 5.0, "titulo": "Alcanzas a sacar:", "filas": [["En casa · 8 años", p, False], ["B · 14 años", n * r, True]], "nota": "La misma plata, 6 años más."},
      {"type": "pasos", "dur": 6.0, "titulo": "Si vives del ahorro:", "pasos": ["Compara tasas en varios bancos.", "Divide: que no venza todo junto.", "Confirma el seguro de depósitos."]},
      {"type": "cta", "dur": 5.0, "a": "Mándaselo a quien guarda plata en casa.", "b": "¿Dónde guardas tus ahorros: casa o banco?",
       "supuestos": ("En pesos colombianos. " if co else "") + f"{f(p)} con retiros fijos de {f(r)} al final de cada mes. En casa: {base} meses. Con el saldo al 9 % efectivo anual constante: {n} meses (14 años y 9 meses). Sin impuestos ni comisiones. Con inflación, {f(r)} compra menos cada año. Un plazo fijo no deja retirar antes de vencer. Tasa ilustrativa."}]}
    if co:
        x["voz"] = "em_alex"
        x["narracion"] = "Si guardas tus ahorros en la casa, se te acaban seis años antes. Mira: tienes cien millones y sacas un millón cada mes. En la casa te duran ocho años. En el banco, al nueve por ciento anual, te duran más de catorce. Es la misma plata. Eso sí, divídela, para que no venza toda al mismo tiempo."
    return x
sv("2026-12-30", dura(50000, 500, False)); sv("2026-12-30-co", dura(100_000_000, 1_000_000, True))
# Arriendo: tope = IPC del año calendario anterior (Ley 820 de 2003, art. 20). Dato disponible: IPC anual a nov-2026 = 6,62 % (DANE).
A = 1_200_000; s = A * .0662
print("arriendo sube", f(s), "nuevo", f(A + s), "año", f(s * 12))
sv("2026-12-26-pm", {"formato": "recibo", "fondo": "crema", "hook": "¿Cuánto sube el arriendo?",
 "portada": {"texto": "Tu arriendo en 2027 puede subir", "cifra": f(s), "abajo": "al mes, si pagas $1,2 millones"},
 "escenas": [
  {"type": "recibo", "dur": 7.0, "titulo_recibo": "TU ARRIENDO EN 2027", "lineas": [["Pagas hoy", f(A)], ["Inflación", "6,62 %"], ["Sube al mes", f(s)]], "total": ["AL AÑO", round(s * 12)], "sello": "TOPE APROXIMADO"},
  {"type": "compara", "dur": 5.0, "titulo": "Arriendo al mes:", "filas": [["Hoy", f(A), False], ["Con el alza", f(A + s), True]], "nota": "El dato final sale en enero."},
  {"type": "pasos", "dur": 6.0, "titulo": "Si te lo suben:", "pasos": ["Revisa si ya pasaron 12 meses.", "Compara con la inflación de 2026.", "Pide el aviso por escrito."]},
  {"type": "cta", "dur": 5.0, "a": "Mándaselo a quien vive en arriendo.", "b": "¿Cuánto te subieron este año? Responde con el número.",
   "supuestos": "En pesos colombianos. Vivienda urbana: cada 12 meses el alza no puede superar la inflación del año calendario anterior (Ley 820 de 2003, artículo 20). Inflación anual a noviembre de 2026: 6,62 % (DANE); la de todo 2026 se publica en enero y puede cambiar la cifra. $1.200.000 x 6,62 % = $79.440 al mes. No aplica a locales comerciales."}],
 "voz": "ef_dora",
 "narracion": "¿Cuánto te pueden subir el arriendo en dos mil veintisiete? En vivienda, la ley dice que no más que la inflación del año anterior. Con el último dato, seis coma sesenta y dos por ciento, un arriendo de un millón doscientos subiría casi ochenta mil al mes. El dato final sale en enero. Si te cobran más, pide que te lo expliquen por escrito."})
