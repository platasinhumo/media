"""Serie de búsqueda (TikTok 7:00 p. m.), 18 y 19-dic-2026. Cifras ilustrativas."""
# 18 · Fecha de corte: compra de $600. Fecha de pago = 20 días después del corte; ciclo de 30 días.
# Comprar el día del corte: 20 días para pagar sin interés. Un día después del corte: 29 + 20 = 49 días.
# Si no pagas el total en la fecha de pago: interés de 2,5 % mensual sobre $600 por un mes = $15.
ciclo, corte_a_pago, compra, tasa = 30, 20, 600, 0.025
print("18 · días sin interés: día del corte", corte_a_pago, "| día siguiente", ciclo - 1 + corte_a_pago)
print("18 · interés 1 mes si no pagas el total", compra * tasa, "total", compra * (1 + tasa))
# 19 · Préstamo de libranza vs libre inversión: $5.000 a 36 cuotas fijas, 1,2 % vs 2 % mensual (sin seguros).
def cuota(P, i, n): return P * i / (1 - (1 + i) ** -n)
for nombre, i in (("libranza", .012), ("libre inversión", .02)):
    c = cuota(5000, i, 36); print("19 ·", nombre, "cuota", round(c, 2), "intereses", round(c * 36 - 5000, 2))
print("19 · diferencia", round((cuota(5000, .02, 36) - cuota(5000, .012, 36)) * 36, 2))
