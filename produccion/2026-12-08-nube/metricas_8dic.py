# Revisión martes 8-dic-2026. Uso: python3 metricas_8dic.py igyt.json (salida de list_posts IG+YT con includeMetrics)
import json,statistics as st,sys
# TikTok (list_posts aparte, métricas al 7-dic 21:48 UTC): fecha, tema, gancho, vistas, compartidos, likes, seg. promedio, dur s
tt=[("24-nov","Carro bajo el agua","Carro 100 % financiado",320,0,0,1.71,17.0),
("25-nov","Gasto hormiga","¿$5 al día importan?",275,0,0,1.67,17.0),
("26-nov","Bono $1.000","Te llegó un bono",285,0,3,1.48,17.0),
("27-nov","Mínimo vs doble","Solo el mínimo",296,0,1,1.47,17.0),
("28-nov","Carro nuevo vs usado","¿Carro nuevo o de 3 años?",108,0,2,2.71,31.7),
("29-nov","Cajero ajeno","$2 por retiro",139,0,1,2.26,31.7),
("30-nov","Mínimo + compras","Debes $2.000",347,0,0,2.63,31.7),
("1-dic","Préstamo en app (E1)","¿Te prestan $100 en una app?",145,0,1,2.41,31.7),
("2-dic","Suscripciones (E1)","Pagas apps que ya no usas",51,0,0,1.78,31.7),
("3-dic","Seguro del crédito (E1)","Tu crédito trae un seguro",77,0,0,2.43,31.7),
("4-dic","Remesas (E1)","¿Mandas plata a tu casa?",220,0,2,2.09,31.7),
("5-dic","Garantía extendida (E1)","¿Te venden garantía extendida?",103,0,0,1.44,31.7)]
def s(v): return f"n={len(v)} media={st.mean(v):.0f} mediana={st.median(v):.0f} max={max(v)}"
print("TikTok 24-nov a 5-dic",s([x[3] for x in tt]))
pre=[x for x in tt if "E1" not in x[1]]; e1=[x for x in tt if "E1" in x[1]]
print("TikTok pre-E1 (24-30 nov)",s([x[3] for x in pre]),"seg",round(st.mean(x[6] for x in pre),2))
print("TikTok E1 (1-5 dic)",s([x[3] for x in e1]),"seg",round(st.mean(x[6] for x in e1),2))
print("31,7s % visto medio",round(100*st.mean(x[6]/x[7] for x in tt if x[7]>30),1),"| 17s",round(100*st.mean(x[6]/x[7] for x in tt if x[7]<30),1))
print("compartidos",sum(x[4] for x in tt),"likes",sum(x[5] for x in tt))
for r in sorted(tt,key=lambda x:-x[3])[:5]: print(" top",r[0],r[1],r[2],r[3],f"{r[6]}s")
raw=json.load(open(sys.argv[1])); d=json.loads(raw[0]['text']); posts=[e['node'] for e in d['edges']]
for ch in ["instagram","youtube"]:
  rows=[(p['dueAt'][:10],{m['type']:m['value'] for m in p.get('metrics') or []}) for p in posts if p['channelService']==ch]
  keys=sorted(set(k for _,m in rows for k in m)); vk='views' if 'views' in keys else 'reach'
  print(ch,keys); print(ch,s([m.get(vk,0) for _,m in rows]))
  for k in ['shares','saves','comments','reactions','follows','newFollowers']:
    if k in keys: print(' ',k,sum(m.get(k,0) for _,m in rows))
  for dte,m in rows: print('  ',dte,m.get(vk),m.get('averageTimeWatched'))
