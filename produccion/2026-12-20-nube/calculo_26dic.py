"""Plata Sin Humo · 26-dic (12:00, E4 Trampa del banco #4): seguro "incluido" en un préstamo de $5.000 a 24 cuotas al 1,8 % mensual. Cifras ilustrativas."""
def cuota(P, i, n): return P * i / (1 - (1 + i) ** -n)
P, i, n, seg = 5000, 0.018, 24, 15
c = cuota(P, i, n)
print("cuota sin seguro", round(c, 2), "con seguro", round(c + seg, 2))
print("total sin seguro", round(c * n, 2), "intereses", round(c * n - P, 2))
print("seguro total", seg * n, "total con seguro", round((c + seg) * n, 2))
# tasa mensual equivalente con el seguro (TIR)
lo, hi = 0.0, 0.1
for _ in range(200):
    m = (lo + hi) / 2
    pv = sum((c + seg) / (1 + m) ** k for k in range(1, n + 1))
    lo, hi = (m, hi) if pv > P else (lo, m)
print("tasa mensual equivalente", round(m * 100, 2), "%", "EA", round(((1 + m) ** 12 - 1) * 100, 1), "%", "EA sin seguro", round(((1 + i) ** 12 - 1) * 100, 1), "%")
