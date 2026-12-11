"""Cálculos 16 al 18-dic-2026. Cifras ilustrativas."""
# 16-dic · Aumento de sueldo 5 % con inflación 6 %: poder de compra real.
s, a, inf = 1000, 0.05, 0.06
nuevo = s * (1 + a); real = nuevo / (1 + inf)
print("sueldo nuevo", nuevo, "en pesos de hoy", round(real, 2), "pierdes/mes", round(s - real, 2), "al año", round(12 * (s - real), 2))
# 17-dic · Prima de $500: gastarla y seguir debiendo $500 en la tarjeta al 2,5 % mensual 12 meses (sin abonos) vs pagar la deuda.
p, im = 500, 0.025
deuda12 = p * (1 + im) ** 12
print("deuda en 12 meses", round(deuda12, 2), "intereses", round(deuda12 - p, 2), "tasa anual efectiva", round(((1 + im) ** 12 - 1) * 100, 1))
# 18-dic · Impuesto de la casa $600: pagar en enero con 10 % de descuento vs en abril sin descuento.
# Tienes los $600 en enero; lo que no pagas rinde 3 meses al 9 % efectivo anual.
imp, desc, r = 600, 0.10, 1.09 ** (3 / 12) - 1
A = (imp - imp * (1 - desc)) * (1 + r)   # pagas $540 y los $60 restantes rinden
B = imp * (1 + r) - imp                  # los $600 rinden y en abril pagas $600
print("A enero paga", imp * (1 - desc), "te queda en abril", round(A, 2), "| B abril te queda", round(B, 2), "dif", round(A - B, 2), "rend B", round(imp * r, 2))
