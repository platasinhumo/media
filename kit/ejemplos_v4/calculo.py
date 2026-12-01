"""Cálculos de los ejemplos v4 (sistema francés, cuota fija)."""
def cuota(P, i, n): return P * i / (1 - (1 + i) ** -n)
c = cuota(800, 0.025, 12); print("navidad", round(c, 2), round(c * 12, 2), round(c * 12 - 800, 2))
for k, i in (("A", 0.012), ("B", 0.025)):
    c = cuota(2000, i, 24); print("matricula", k, round(c, 2), round(c * 24, 2), round(c * 24 - 2000, 2))
