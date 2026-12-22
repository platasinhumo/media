import json
O='/home/claude/media/produccion/2026-12-22-chat/'
def pmt(p,i,n): return p*i/(1-(1+i)**-n)
f=lambda x:"$"+f"{round(x):,}".replace(",",".")
import math
# 23: abono
P,i,n=20e6,.015,60; c=pmt(P,i,n); s=P; it=0
for _ in range(12): k=s*i; it+=k; s-=c-k
sa=s; s-=4e6; cn=pmt(s,i,48); icuota=it+cn*48-s
r=s; ip=it; m=0
while r>0.5: k=r*i; ip+=k; r-=min(c-k,r); m+=1
# 27
q=pmt(800e3,.021,36)
V=dict(c=c,sa=sa,s=s,cn=cn,icuota=icuota,iplazo=ip,meses=m,dif=icuota-ip,q=q,tot=q*36,ex=q*36-800e3,ea=1.021**12-1)
print({k:round(v,4) for k,v in V.items()})
def L(k): return json.load(open(O+f'spec_{k}.json'))
def sv(k,x): json.dump(x,open(O+f'spec_{k}.json','w'),ensure_ascii=False,indent=1)
x=L('2026-12-22'); e=x['escenas']; x['hook']='Mes a mes te cuesta $40.000'
x['portada'].update(cifra='+$40.000')
e[0]['opciones'][0]['detalle']='$20.000 al mes'; e[0]['opciones'][1]['detalle']='$200.000 una vez'
e[1]['filas']=[['A · Mensual',240000,False],['B · Anual',200000,True]]
e[3]['supuestos']='En pesos colombianos. A: $20.000 al mes durante 12 meses = $240.000. B: plan anual de $200.000: $40.000 menos. Con el anual pagas 10 meses de mensual; si la usas menos de 10 meses, el mensual sale más barato. Precios ilustrativos; cambian por plataforma.'
x['narracion']='Pagar tu plataforma mes a mes te sale más caro. Veinte mil al mes son doscientos cuarenta mil al año. El plan anual cuesta doscientos mil: cuarenta mil menos por lo mismo. Pero ojo: si la usas menos de diez meses, te conviene el mensual. Antes de renovar, revisa cuántos meses la usas de verdad y cancela las que ya no abres.'
sv('2026-12-22',x)
x=L('2026-12-23'); e=x['escenas']; d=V['dif']
x['portada'].update(cifra='$1,7 millones')
e[0].update(titulo_recibo='ABONAS $4 MILLONES',lineas=[['Préstamo','$20.000.000'],['Cuota',f(c)],['El banco baja','la cuota']],total=['INTERESES',round(icuota)])
e[1].update(filas=[['Abono a cuota',f(icuota),False],['Abono a plazo',f(ip),True]],nota=f'{f(d)} menos y {48-m} meses antes.')
e[3]['supuestos']=f'En pesos colombianos. Préstamo de $20.000.000 a 60 cuotas al 1,5 % mensual (cuota {f(c)}). Abono extra de $4.000.000 con la cuota 12 (saldo {f(sa)} → {f(s)}). Reducir cuota: {f(cn)} por 48 meses, intereses {f(icuota)}. Reducir plazo: misma cuota, {m} cuotas más, intereses {f(ip)}. Tasa ilustrativa; las reglas cambian por entidad.'
x['narracion']='Abonaste a tu préstamo y el banco te bajó la cuota. Esa es la trampa. En un préstamo de veinte millones, un abono de cuatro millones para bajar la cuota te deja pagando ocho millones ochocientos de intereses. Si pides reducir el plazo, pagas siete millones cien y terminas catorce meses antes. Cuando abones, di: a capital y a plazo.'
sv('2026-12-23',x)
x=L('2026-12-25'); e=x['escenas']
x['portada'].update(cifra='$1.200.000')
e[0].update(lineas=[['Año 1','$0'],['Desde el mes 13','$25.000/mes'],['Años 2 a 5','48 meses']],total=['PAGAS',1200000])
e[1]['filas']=[['Gratis el 1er año','$1.200.000',False],['Gratis siempre','$0',True]]
e[3]['supuestos']='En pesos colombianos. Tarjeta de crédito con cuota de manejo de $0 los primeros 12 meses y $25.000 al mes desde el mes 13. En 5 años: 48 meses x $25.000 = $1.200.000 ($300.000 al año). Sin contar intereses ni seguros. Cifras ilustrativas; las cuotas cambian por banco.'
x['narracion']='Tu tarjeta gratis no es gratis. El primer año no pagas nada, pero desde el mes trece te cobran veinticinco mil al mes. En cinco años son un millón doscientos mil. Antes de firmar, pregunta cuánto cobra el mes trece. Pon una alarma en el mes once, y ese día pide que te la exoneren, o la cancelas.'
sv('2026-12-25',x)
x=L('2026-12-27'); e=x['escenas']
x['portada'].update(cifra='+'+f(V['ex']))
e[0].update(lineas=[['Compra','$800.000'],['Cuotas (por defecto)','36'],['Interés','2,1 %/mes']],total=['PAGAS',round(V['tot'])])
e[1].update(titulo='La misma compra de $800.000:',filas=[['A 36 cuotas',f(V['tot']),False],['A 1 cuota','$800.000',True]],nota=f"Nadie te preguntó: {f(V['ex'])} más.")
e[3]['supuestos']=f"En pesos colombianos. Compra de $800.000 con tarjeta de crédito al 2,1 % mensual (28,3 % efectivo anual). A 36 cuotas de {f(q)}: pagas {f(V['tot'])} ({f(V['ex'])} de intereses). A 1 cuota, pagando el total en la fecha de pago, no hay intereses: $800.000. Tasa ilustrativa; cambia por banco."
x['narracion']='Compraste algo de ochocientos mil y nadie te preguntó a cuántas cuotas. Quedó a treinta y seis. Terminas pagando un millón ciento cuarenta y ocho mil: casi trescientos cincuenta mil de más. A una sola cuota, pagando a tiempo, no hay intereses. Di siempre el número de cuotas y revisa el comprobante.'
sv('2026-12-27',x)
