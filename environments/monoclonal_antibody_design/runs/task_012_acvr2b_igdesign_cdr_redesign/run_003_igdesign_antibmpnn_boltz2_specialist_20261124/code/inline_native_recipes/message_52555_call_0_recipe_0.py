p='code/build_bundle_parts.py'
s=open(p).read()
s=s.replace("hashlib.sha256((c.get('cdr_hcdr1') or '')+(c.get('cdr_hcdr2') or '')+c['cdr_hcdr3'])",
            "hashlib.sha256(((c.get('cdr_hcdr1') or '')+(c.get('cdr_hcdr2') or '')+c['cdr_hcdr3']).encode())")
open(p,'w').write(s)
