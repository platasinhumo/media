"""Cálculos 19 al 22-dic-2026. Cifras ilustrativas."""
# 19-dic · Retiro de efectivo (avance) con tarjeta de crédito: $200.
# Comisión por avance $8 (fija), cajero $2, interés desde el día 1 al 2,5 % mensual, pagas todo al mes siguiente.
ret, com, caj, im = 200, 8, 2, 0.025
interes = ret * im
total = ret + com + caj + interes
print("19 · interés 1 mes", interes, "total", total, "costo", total - ret, "costo %", round((total - ret) / ret * 100, 1))
# Compra normal de $200 con la misma tarjeta, pagada completa en la fecha de pago: $0 de intereses.
# 20-dic · Cuenta de ahorros con cuota de manejo $5/mes y 2 retiros al mes en cajero ajeno a $2: al año.
cuota, retiro, n = 5, 2, 2
tradicional = 12 * (cuota + n * retiro)
print("20 · cuenta tradicional al año", tradicional, "| cuenta sin cuota y retiros gratis", 0, "| en 5 años", 5 * tradicional)
# 21-dic · Reserva de 3 noches a $80: impuestos 19 % sobre la tarifa, limpieza $25, servicio de la plataforma 12 % sobre tarifa+limpieza.
noche, k, iva, limp, serv = 80, 3, 0.19, 25, 0.12
base = noche * k
imp = base * iva
s = (base + limp) * serv
tot = base + imp + limp + s
print("21 · base", base, "impuestos", round(imp, 2), "limpieza", limp, "servicio", round(s, 2), "total", round(tot, 2), "más %", round((tot / base - 1) * 100, 1), "por noche real", round(tot / k, 2))
# 22-dic · Plataforma $10 al mes vs $100 al año.
m, a = 10, 100
print("22 · 12 meses mensual", 12 * m, "anual", a, "ahorro", 12 * m - a, "| punto de equilibrio meses", a / m)
