"""Plata Sin Humo · 25-dic (12:00, E4 Trampa del banco #3): tarjeta de crédito "gratis" el primer año.
Cuota de manejo $0 los 12 primeros meses y $13 al mes desde el mes 13. Horizonte 5 años. Cifras ilustrativas."""
cuota = 13
meses_pago = 5 * 12 - 12
total5 = cuota * meses_pago
print("cuota de manejo años 2 a 5:", meses_pago, "meses x", cuota, "=", total5)
print("por año desde el año 2:", cuota * 12)
print("en 10 años:", cuota * (10 * 12 - 12))
