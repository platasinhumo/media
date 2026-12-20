"""Plata Sin Humo · 27-dic (12:00, E4 Trampa #5): compra de $400 con tarjeta que queda a 36 cuotas por defecto, 2,3 % mensual.
22-dic 7 p. m. (búsqueda): fondo de emergencia con gastos de $800 al mes. Cifras ilustrativas."""
def cuota(P, i, n): return P * i / (1 - (1 + i) ** -n)
P, i = 400, 0.023
for n in (1, 36):
    c = cuota(P, i, n) if n > 1 else P
    print(n, "cuotas: cuota", round(c, 2), "total", round(c * n, 2), "intereses", round(c * n - P, 2))
print("EA", round(((1 + i) ** 12 - 1) * 100, 1), "%")
# fondo de emergencia
g, ahorro = 800, 100
for m in (3, 6):
    print(m, "meses de gastos =", g * m, "; ahorrando", ahorro, "al mes tardas", g * m // ahorro, "meses")
