import json,statistics as st,sys
raw=json.load(open(sys.argv[1]))
d=json.loads(raw[0]['text'])
posts=[e['node'] for e in d['edges']]
# TikTok (from separate list_posts call)
tt=[("17-nov","Carro 72 vs 36",153,0,1,1.65),("18-nov","Cena a 36 cuotas",314,0,3,1.45),("19-nov","Inicial 10 vs 30",92,0,0,0.78),
("20-nov","Celular 24 cuotas",188,0,1,1.18),("21-nov","Mínimo $60, $10 a capital",128,0,0,0.84),("22-nov","Moto 48 vs 24",198,0,0,1.81),
("23-nov","Abono: plazo vs cuota",372,0,2,3.14),("24-nov","Carro bajo el agua",320,0,0,3.24),("25-nov","Gasto hormiga $5/día",275,0,0,2.87),
("26-nov","Bono $1.000",284,0,3,2.89),("27-nov","Mínimo vs doble mínimo",263,0,1,2.87),("28-nov","Carro nuevo vs usado (31,7 s)",108,0,2,5.01)]
def s(v): return f"n={len(v)} media={st.mean(v):.0f} mediana={st.median(v):.0f} max={max(v)}"
v=[x[2] for x in tt]; print("TikTok",s(v)); print("shares",sum(x[3] for x in tt),"likes",sum(x[4] for x in tt))
print("TikTok 22-28",s([x[2] for x in tt[5:]]))
for r in sorted(tt,key=lambda x:-x[2])[:5]: print(r)
for ch in ["instagram","youtube"]:
  ps=[p for p in posts if p['channelService']==ch]
  rows=[]
  for p in ps:
    m={x['type']:x['value'] for x in p.get('metrics') or []}
    rows.append((p['dueAt'][:10],m))
  keys=set(k for _,m in rows for k in m)
  print(ch,sorted(keys))
  vk='views' if 'views' in keys else 'reach'
  print(ch,s([m.get(vk,0) for _,m in rows]))
  for k in ['shares','saves','comments','reactions','follows','newFollowers']:
    if k in keys: print(' ',k,sum(m.get(k,0) for _,m in rows))
  for dte,m in rows: print('  ',dte,m.get(vk),m.get('shares'),m.get('saves'))
