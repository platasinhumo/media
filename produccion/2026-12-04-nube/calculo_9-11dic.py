"""Cálculos 9 al 11-dic-2026 (sistema francés, cuota fija)."""
def cuota(P, i, n): return P * i / (1 - (1 + i) ** -n)
# 9-dic · Navidad $800 a 12 cuotas al 2,5 % mensual
c = cuota(800, 0.025, 12); print("navidad cuota", round(c, 2), "total", round(c*12, 2), "intereses", round(c*12-800, 2))
# 10-dic · Matrícula $2.000 a 24 meses
r = {}
for k, i in (("A", 0.012), ("B", 0.025)):
    c = cuota(2000, i, 24); r[k] = c*24-2000; print("matricula", k, round(c, 2), round(c*24, 2), round(r[k], 2))
print("diferencia", round(r["B"]-r["A"], 2))
# 11-dic · Domicilio en app
comida, recargo, envio, servicio = 20, 20*0.15, 2, 2
total = comida + recargo + envio + servicio
print("domicilio total", total, "extra", total-comida, "pct", round((total/comida-1)*100, 1))
n = 2*52; print("al año", comida*n, total*n, "diferencia", (total-comida)*n)
