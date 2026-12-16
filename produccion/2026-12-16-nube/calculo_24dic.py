"""Plata Sin Humo · 24-dic (12:00, E4 Trampa del banco #2): crédito preaprobado de $3.000 al 2 % mensual, 36 vs 12 cuotas. Cifras ilustrativas."""
def cuota(P, i, n): return P * i / (1 - (1 + i) ** -n)
P, i = 3000, 0.02
for n in (12, 36):
    c = cuota(P, i, n)
    print(n, "cuotas: cuota", round(c, 2), "total", round(c * n, 2), "intereses", round(c * n - P, 2))
c12, c36 = cuota(P, i, 12), cuota(P, i, 36)
print("diferencia intereses", round(c36 * 36 - c12 * 12, 2))
print("efectivo anual", round(((1 + i) ** 12 - 1) * 100, 1), "%")
