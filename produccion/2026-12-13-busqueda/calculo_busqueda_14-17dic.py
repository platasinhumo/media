"""Serie de búsqueda (TikTok 7:00 p. m.), 14 al 17-dic-2026. Cifras ilustrativas."""
# 14 · Pagar tarde la tarjeta: pago mínimo de $300 pagado 10 días tarde.
# Cargo por pago tardío $15 fijo; interés de mora 3 % mensual sobre $300 por 10 días (10/30 de mes).
p, cargo, mora, dias = 300, 15, 0.03, 10
im = p * mora * dias / 30
print("14 · mora", round(im, 2), "extra", round(cargo + im, 2))
# 15 · Compra de cartera: $3.000 a 24 cuotas fijas al 2,5 % mensual vs 1,5 % mensual (sin seguros ni comisión de estudio).
def cuota(P, i, n): return P * i / (1 - (1 + i) ** -n)
P, n = 3000, 24
for i in (0.025, 0.015):
    c = cuota(P, i, n); print("15 · tasa", i, "cuota", round(c, 2), "intereses", round(c * n - P, 2))
c1, c2 = cuota(P, .025, n), cuota(P, .015, n)
print("15 · ahorro", round((c1 - c2) * n, 2))
# 16 · 2 % mensual en efectivo anual, sobre $1.000 un año sin abonos.
print("16 · EA", round((1.02 ** 12 - 1) * 100, 2), "saldo", round(1000 * 1.02 ** 12, 2), "simple", 1000 * 0.24)
# 17 · Avalancha vs bola de nieve: deuda A $800 al 1,5 % mensual, deuda B $2.000 al 3 % mensual.
# Pagas $250 al mes en total: $50 a la que no es prioridad y el resto a la prioridad; al saldar una, todo va a la otra.
def sim(orden):
    s = {"A": [800.0, .015], "B": [2000.0, .03]}; tot = 0; m = 0
    while any(v[0] > 0.005 for v in s.values()):
        m += 1
        for k, v in s.items():
            if v[0] > 0: it = v[0] * v[1]; v[0] += it; tot += it
        pago = 250.0; vivos = [k for k in orden if s[k][0] > 0]
        for k in vivos[1:]:
            x = min(50, s[k][0]); s[k][0] -= x; pago -= x
        k = vivos[0]; x = min(pago, s[k][0]); s[k][0] -= x; pago -= x
        if pago > 0 and len(vivos) > 1:
            k = vivos[1]; x = min(pago, s[k][0]); s[k][0] -= x
    return round(tot, 2), m
print("17 · bola de nieve (A primero)", sim(["A", "B"]), "avalancha (B primero)", sim(["B", "A"]))
