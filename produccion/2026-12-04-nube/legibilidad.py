import json,sys
def words(x):
    if isinstance(x,str): return len([t for t in x.split() if any(c.isalnum() for c in t)])
    if isinstance(x,(int,float)): return 1
    if isinstance(x,bool): return 0
    if isinstance(x,list): return sum(words(i) for i in x if not isinstance(i,bool))
    if isinstance(x,dict): return sum(words(v) for k,v in x.items() if k not in("type","dur","supuestos","letra"))
    return 0
for f in sys.argv[1:]:
    s=json.load(open(f)); tot=0
    for e in s["escenas"]:
        w=words(e)+(len(s["hook"].split()) if e["type"] in("recibo","quiz") else 0)
        print(f, e["type"], e["dur"], w, round(w/4,2), "OK" if e["dur"]>=w/4 else "FALLA"); tot+=e["dur"]
    print("total",tot, "hook", len(s["hook"]))
