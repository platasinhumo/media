"""Cifras de los videos del 22 al 28-dic a escala de pesos colombianos (E6)."""
def pmt(p,i,n): return p*i/(1-(1+i)**-n)
def vp(c,i,n): return c*(1-(1+i)**-n)/i
def tir(p,c,n):
    a,b=0.0001,.2
    for _ in range(200):
        m=(a+b)/2
        if vp(c,m,n)>p: a=m
        else: b=m
    return m
f=lambda x:f"{round(x):,}".replace(",",".")
print("22pm fondo", f(2e6*3), f(2e6*6), 6e6/250e3, 12e6/250e3)
print("23pm sueldo", f(vp(900e3,.015,60)), f(vp(1.2e6,.015,60)), "EA",1.015**12-1)
a=pmt(15e6,.018,36); b=pmt(15e6,.018,12); print("24 preap",f(a),f(a*36),f(b),f(b*12),"dif",f(a*36-b*12),"EA",1.018**12-1)
c=pmt(20e6,.018,24); i=tir(20e6,c+60e3,24); print("26 seguro",f(c),f(c*24),f(c+60e3),f((c+60e3)*24),"dif",f(60e3*24),"EA",(1+i)**12-1)
s=vp(c,.018,12); r=pmt(s,.018,36); print("28 refi",f(s),f(12*c),f(r),f(36*r),"dif",f(36*r-12*c))
u=1.2927**(1/12)-1; un=1.2834**(1/12)-1; print("24pm usura",u,un,f(3e6*u),f(3e6*un), "anual aprox 12x", f(36e6*u))
