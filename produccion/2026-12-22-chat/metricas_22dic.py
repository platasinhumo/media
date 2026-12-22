"""Uso: metricas_22dic.py list_posts_tiktok.json (Buffer, includeMetrics)."""
import json,sys,statistics as st
P=[]
for p in json.load(open(sys.argv[1])):
    for x in p.get('edges',[]):
        n=x['node']
        if n['status']!='sent': continue
        m={i['type']:i['value'] for i in n['metrics']}; v=n['assets'][0]['video']['durationMs']/1000
        h=int(n['dueAt'][11:13]); d=n['dueAt'][5:10]
        P.append((n['dueAt'],h,m['views'],m['averageTimeWatched'],100*m['averageTimeWatched']/v,m['shares'],m['reactions'],m['comments']))
def r(t,f):
    q=[p for p in P if f(p)]
    print(f"{t:38s} n={len(q):2d} media={st.mean(p[2] for p in q):.0f} mediana={st.median(p[2] for p in q):.0f} max={max(p[2] for p in q)} seg={st.median(p[3] for p in q):.2f} %visto={st.median(p[4] for p in q):.1f} comp={sum(p[5] for p in q)} mg={sum(p[6] for p in q)} com={sum(p[7] for p in q)}")
a='2026-'
r('v2 14 a 27-nov (17 s)',lambda p:p[0][:10]<='2026-11-27')
r('v3 28-nov a 8-dic (31,7 s)',lambda p:'2026-11-28'<=p[0][:10]<='2026-12-08')
r('E2 v4 9 a 15-dic 12:00',lambda p:'2026-12-09'<=p[0][:10]<='2026-12-15' and p[1]==17)
r('E3 A pares 16,18',lambda p:p[0][:10] in('2026-12-16','2026-12-18') and p[1]==17)
r('E3 B impares 17',lambda p:p[0][:10] in('2026-12-17',) and p[1]==17)
r('Voz 7pm 14 a 18 (72 h)',lambda p:'2026-12-15'<=p[0][:10]<='2026-12-19' and p[1]==0)
r('Voz 7pm 14 a 21',lambda p:'2026-12-15'<=p[0][:10] and p[1]==0)
r('Sin voz 12:00 14 a 21',lambda p:'2026-12-14'<=p[0][:10] and p[1]==17)
r('Todo v4 9 a 21',lambda p:'2026-12-09'<=p[0][:10])
r('Todo 14-nov a 21-dic',lambda p:1)
