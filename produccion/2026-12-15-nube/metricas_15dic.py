# Mirada temprana E2 · métricas Buffer TikTok al 15-dic 13:57 UTC (list_posts includeMetrics)
# (fecha, version, dur_s, vistas, seg_vistos, me_gusta, comentarios, compartidos, tema, gancho)
from statistics import mean, median
P = [
 ("01-dic","v3",31.7,145,1.45,1,0,0,"préstamo en app","¿Te prestan $100 en una app?"),
 ("02-dic","v3",31.7,51,0.73,0,0,0,"suscripciones","Pagas apps que ya no usas"),
 ("03-dic","v3",31.7,77,1.37,0,0,0,"seguro del crédito","Tu crédito trae un seguro"),
 ("04-dic","v3",31.7,231,1.53,2,0,0,"remesas","¿Mandas plata a tu casa?"),
 ("05-dic","v3",31.7,104,0.73,0,0,0,"garantía extendida","¿Te venden garantía extendida?"),
 ("06-dic","v3",31.7,91,3.10,0,0,0,"viaje a cuotas","Pagas el viaje hasta noviembre"),
 ("07-dic","v3",31.7,192,2.09,1,0,0,"plata quieta","Tu plata quieta pierde $129"),
 ("08-dic","v3",31.7,105,1.41,0,0,0,"tarjeta del almacén","Tu descuento de $40 cuesta $170"),
 ("09-dic","v4",21.5,198,1.66,1,0,0,"regalos a cuotas","Pagas esta Navidad hasta 2027"),
 ("10-dic","v4",23.0,170,1.90,0,0,0,"matrícula","¿Cuál pagas tú?"),
 ("11-dic","v4",22.0,1,0.0,0,0,0,"domicilios","Tu domicilio de $20 cuesta $27"),
 # sin 72 h (solo referencia):
 ("12-dic*","v4",23.0,298,2.91,3,1,0,"cuotas sin interés","¿Cuotas sin interés o contado?"),
 ("13-dic*","v4",22.0,112,1.76,1,0,0,"boletas","Tu boleta de $80 cuesta $101"),
 ("14-dic*","v4",23.0,140,2.01,0,0,0,"cobro en tu moneda","¿Te cobro en tu moneda?"),
 ("14-dic pm*","v4+voz",23.0,80,3.09,1,0,0,"mora (búsqueda, voz mujer)","Pagar tarde la tarjeta"),
]
def resumen(rows, nombre):
    v=[r[3] for r in rows]; s=[r[4] for r in rows if r[3]>1]; pv=[r[4]/r[2]*100 for r in rows if r[3]>1]
    print(f"{nombre}: n={len(rows)} vistas media {mean(v):.0f} mediana {median(v):.0f} máx {max(v)} | seg vistos mediana {median(s):.2f} | % visto mediana {median(pv):.1f}")
c72=[r for r in P if "*" not in r[0]]
resumen(c72,"TikTok con 72 h (1 a 11-dic)")
resumen([r for r in c72 if r[1]=="v3"],"v3 (1 a 8-dic)")
resumen([r for r in c72 if r[1]=="v4"],"v4 con 72 h (9 a 11-dic)")
resumen([r for r in P if r[1]=="v4"],"v4 todos (9 a 14-dic, incl. <72 h)")
print("compartidos:",sum(r[7] for r in P),"comentarios:",sum(r[6] for r in P),"me gusta:",sum(r[5] for r in P))
print("Top 5 (72 h):")
for r in sorted(c72,key=lambda r:-r[3])[:5]: print(" ",r[0],r[3],r[8],"·",r[9])
