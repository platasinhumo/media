# Cálculos 5 al 8-dic-2026 (Plata Sin Humo). Cifras ilustrativas.
def pmt(P,r,n): return P*r/(1-(1+r)**-n)

print("== 5-dic: garantía extendida ==")
tv=600; g=90
print("garantía % del precio", round(g/tv*100,1), "por mes en 24 meses", round(g/24,2))
compras={"Televisor":600,"Celular":400,"Nevera":900,"Portátil":800,"Lavadora":700}
tot=sum(compras.values()); print("5 compras",tot,"garantías al 15 %",round(tot*0.15))

print("== 6-dic: viaje a 12 cuotas ==")
P=1200; r=0.025; n=12
c=pmt(P,r,n); print("cuota",round(c,2),"total",round(c*n),"interés",round(c*n-P))
print("ahorrando $100/mes 12 meses antes: interés 0, total",100*12)
print("ahorro mensual equivalente a la cuota:",round(c,2))

print("== 7-dic: plata quieta en la cuenta ==")
S=3000; a=0.005; b=0.09; infl=0.05
fa=S*(1+a); fb=S*(1+b)
print("cuenta 0,5 % EA ganas",round(fa-S),"depósito a plazo 9 % EA ganas",round(fb-S),"dif",round(fb-fa))
print("poder de compra con inflación 5 %: cuenta",round(fa/(1+infl)),"plazo",round(fb/(1+infl)))
print("pérdida real cuenta",round(S-fa/(1+infl)))

print("== 8-dic: tarjeta de almacén con 10 % de descuento ==")
compra=400; desc=0.10*compra; fin=compra-desc
rt=0.03; nt=12; cm=8
ct=pmt(fin,rt,nt); interes=ct*nt-fin; manejo=cm*12
print("descuento",desc,"financiado",fin,"cuota",round(ct,2),"interés",round(interes),"cuota manejo año",manejo,"costo total",round(interes+manejo),"neto vs descuento",round(interes+manejo-desc))
print("tasa EA 3 % mensual",round(((1+rt)**12-1)*100,1))
