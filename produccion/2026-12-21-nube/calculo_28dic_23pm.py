"""Plata Sin Humo · 21-dic. Cifras ilustrativas.
28-dic (12:00, E4 Trampa del banco #6): el banco te llama para bajar la cuota (refinanciar a más plazo).
23-pm (búsqueda): cuánto me prestan con mi sueldo (cuota 30 % vs 40 % del ingreso)."""
def cuota(P, i, n): return P * i / (1 - (1 + i) ** -n)
def pv(c, i, n): return c * (1 - (1 + i) ** -n) / i
# 28-dic
P, i, n = 5000, 0.018, 24
c = cuota(P, i, n)
saldo = pv(c, i, 12)  # saldo tras pagar 12 cuotas
c2 = cuota(saldo, i, 36)
A = c * 12; B = c2 * 36
print("cuota original", round(c, 2), "saldo tras 12", round(saldo, 2))
print("A sigue: 12 cuotas", round(c, 2), "total", round(A, 2), "intereses", round(A - saldo, 2))
print("B refinancia 36:", round(c2, 2), "total", round(B, 2), "intereses", round(B - saldo, 2))
print("diferencia", round(B - A, 2), "cuota baja", round(c - c2, 2), "meses extra", 36 - 12)
# 23-pm
sueldo, j, m = 1500, 0.015, 60
for pct in (0.30, 0.40):
    q = sueldo * pct
    print(f"cuota {pct:.0%} = {q:.0f} -> prestan {pv(q, j, m):.2f}; te queda {sueldo-q:.0f}; intereses {q*m-pv(q,j,m):.2f}; EA {((1+j)**12-1)*100:.1f}%")
