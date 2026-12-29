"""Uso: metricas_29dic.py SALIDA_list_posts.json (Buffer, sent, includeMetrics). Corte de 72 h: 29-dic 18:40Z."""
import json,sys,statistics as st
r=json.load(open(sys.argv[1])); d=json.loads(r[0]['text']) if 'text' in r[0] else r[0]
P=[]
for e in d['edges']:
    n=e['node']; m={i['type']:i['value'] for i in n.get('metrics') or []}
    if not m: continue
    P.append(dict(c=n['channelService'],t=n['dueAt'][:16],v=m['views'],s=m.get('averageTimeWatched',0),p=100*m.get('averageTimeWatched',0)/(n['assets'][0]['video']['durationMs']/1000),sh=m.get('shares',0),g=m.get('saves',0),mg=m['reactions'],co=m['comments'],x=n['text'][:45]))
C='2026-12-26T18:40'
def r(t,q):
    if not q: return
    print(f"{t:36s} n={len(q):2d} media={st.mean(p['v'] for p in q):.0f} mediana={st.median(p['v'] for p in q):.0f} max={max(p['v'] for p in q)} seg={st.median(p['s'] for p in q):.2f} %visto={st.median(p['p'] for p in q):.1f} comp={sum(p['sh'] for p in q)} guard={sum(p['g'] for p in q)} mg={sum(p['mg'] for p in q)} com={sum(p['co'] for p in q)}")
T=[p for p in P if p['c']=='tiktok']; pm=lambda p:p['t'][11:13]=='00'
a=[p for p in T if p['t']<'2026-12-22T17']; b=[p for p in T if '2026-12-22T17'<=p['t']<=C]; b0=[p for p in T if '2026-12-22T17'<=p['t']<'2026-12-29T17']
r('TikTok 14-21 dic',a); r('  12:00 sin voz',[p for p in a if not pm(p)]); r('  7pm con voz',[p for p in a if pm(p)])
r('E6 72 h',b); r('  12:00',[p for p in b if not pm(p)]); r('  7pm',[p for p in b if pm(p)])
r('E6 todo hasta 28-dic (incl. <72 h)',b0); r('  12:00',[p for p in b0 if not pm(p)]); r('  7pm',[p for p in b0 if pm(p)])
# E5: 7 p. m. hora Bogota = dia anterior en UTC; par (Bogota) = mujer
dia=lambda p:int(p['t'][8:10])-1
for t,s in (('todos',[p for p in T if pm(p)]),('72 h',[p for p in T if pm(p) and p['t']<=C])):
    r('E5 mujer '+t,[p for p in s if dia(p)%2==0]); r('E5 hombre '+t,[p for p in s if dia(p)%2])
for c in('instagram','youtube'): r(c+' 72 h',[p for p in P if p['c']==c and p['t']<=C])
print('top vistas 72 h'); [print(p['t'],p['v'],p['s'],p['x']) for p in sorted([p for p in T if p['t']<=C],key=lambda p:-p['v'])[:5]]
print('top segundos'); [print(p['t'],p['v'],p['s'],p['x']) for p in sorted(T,key=lambda p:-p['s'])[:6]]
