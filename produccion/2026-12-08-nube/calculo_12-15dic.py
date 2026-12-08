"""Cálculos 12 al 15-dic-2026. Cifras ilustrativas."""
# 12-dic · TV $1.000: 12 cuotas sin interés vs contado con 10 % de descuento.
# Con cuotas, el dinero no pagado se deja en una cuenta al 9 % efectivo anual (tasa mensual equivalente).
P, n = 1000, 12
im = 1.09 ** (1/12) - 1
cuota = P / n
saldo, gan = float(P), 0.0
for m in range(n):  # cuota pagada a fin de cada mes; el saldo restante rinde durante el mes
    g = saldo * im; gan += g; saldo += g - cuota
print("12 cuotas sin interés: cuota", round(cuota, 2), "rendimiento ganado", round(gan, 2), "costo neto", round(P - gan, 2))
contado = P * 0.9
print("contado", contado, "diferencia", round(P - gan - contado, 2), "tasa mensual", round(im*100, 3))
# 13-dic · Boleta de concierto $80 con cargos
b, serv, proc, ent = 80, 14, 4, 3
tot = b + serv + proc + ent
print("boleta total", tot, "extra", tot - b, "pct", round((tot/b - 1)*100, 1), "4 boletas", 4*b, 4*tot, "cargos", 4*(tot-b))
# 14-dic · Compras de $1.500 en el exterior: conversión del datáfono (+6 %) vs moneda local con el banco (+2,5 %)
g = 1500; A = g*1.06; B = g*1.025
print("exterior A", A, "B", B, "dif", round(A - B, 2))
# 15-dic · Celular "gratis" en plan de $45 x 24 vs plan solo $25 x 24 + celular $350
con = 45*24; solo = 25*24; cel = 350
print("plan con celular", con, "plan solo", solo, "pagas por el celular", con - solo, "aparte", solo + cel, "dif", con - (solo + cel))
