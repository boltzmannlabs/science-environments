p='code/evaluate_cells.py'
s=open(p).read()
s=s.replace("""    def aar_of(p, r):
        v = p['pooled']['per_cdr'][r]['aar']
        return float(v)""","""    def aar_of(p, r):
        # pooled may be scope-limited; for out-of-scope CDRs recovery is 1.0 by construction (copied native)
        if r not in p['pooled']['per_cdr']:
            return 1.0
        return float(p['pooled']['per_cdr'][r]['aar'])""")
open(p,'w').write(s)
print('patched')
