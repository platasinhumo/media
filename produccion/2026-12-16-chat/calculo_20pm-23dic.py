"""Plata Sin Humo · adelantado el 16-dic (chat): 20-pm, 21-pm (serie de búsqueda) y 23-dic (12:00, E4 #1). Cifras ilustrativas."""
def cuota(P, i, n): return P * i / (1 - (1 + i) ** -n)
# 20-pm · Cuánto rinde un CDT / plazo fijo: $5.000 a 360 días al 9 % EA vs cuenta de ahorros al 1 % EA. Antes de impuestos.
P=5000
cdt, aho = P*0.09, P*0.01
print("20pm CDT", cdt, "ahorros", aho, "dif", cdt-aho, "mensual CDT", round(cdt/12,2))
# Si sacas el CDT antes? no se modela. Tasa diaria no se modela.
# 21-pm · Crédito de vivienda $50.000 al 1 % mensual: 15 años (180) vs 20 años (240).
for n in (180,240):
    c=cuota(50000,.01,n); print("21pm", n, "cuota", round(c,2), "intereses", round(c*n-50000,2), "total", round(c*n,2))
c15,c20=cuota(50000,.01,180),cuota(50000,.01,240)
print("21pm dif intereses", round(c20*240-c15*180,2), "dif cuota", round(c15-c20,2))
# 23 · Trampas del banco #1: abono extra. Crédito $10.000 a 60 cuotas al 1,5 % mensual. Abono de $2.000 junto con la cuota 12.
i,n,P=.015,60,10000
c=cuota(P,i,n)
s=P
for k in range(12): s=s*(1+i)-c
pag12=c*12
s2=s-2000
# A: reduce cuota (mismo plazo restante 48)
ca=cuota(s2,i,48); intA=pag12+2000+ca*48-P
# B: reduce plazo (misma cuota)
import math
nb=-math.log(1-s2*i/c)/math.log(1+i)
# pagos enteros: nb cuotas completas + ultima parcial
bal=s2; tot=0; m=0
while bal>1e-9:
    m+=1; bal=bal*(1+i)
    p=min(c,bal); tot+=p; bal-=p
intB=pag12+2000+tot-P
print("23 cuota original", round(c,2), "saldo tras 12", round(s,2))
print("23 A reduce cuota: nueva cuota", round(ca,2), "intereses", round(intA,2))
print("23 B reduce plazo: cuotas restantes", m, "nb", round(nb,2), "intereses", round(intB,2))
print("23 dif", round(intA-intB,2), "meses menos", 48-m)
