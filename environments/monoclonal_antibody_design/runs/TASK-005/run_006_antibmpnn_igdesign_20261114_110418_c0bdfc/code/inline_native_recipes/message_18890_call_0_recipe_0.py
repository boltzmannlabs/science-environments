import json, glob
for p in glob.glob("protenix_ref/**/plddt*.json", recursive=True) + glob.glob("protenix_ref/**/summary*", recursive=True) + glob.glob("protenix_ref/**/*.json", recursive=True):
    try:
        d=json.load(open(p))
        if isinstance(d, dict) and any(k in d for k in ("ptm","iptm","ranking","plddt")):
            print(p, {k:round(v,4) if isinstance(v,float) else v for k,v in list(d.items())[:6] if not isinstance(v,(list,dict))})
    except Exception: pass
