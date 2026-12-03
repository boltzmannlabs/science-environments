import json
rows = json.load(open("/home/boltzmann10/.sci/cache/scratch/rfantibody_candidates.json"))
fw_vh = "EVQLVESGGGLVQPGGSLRLSCAASGFNIKDTYIHWVRQAPGKGLEWVARIYPTNGYTRYADSVKGRFTISADTSKNTAYLQMNSLRAEDTAVYYCSRWGGDGFYAMDYWGQGTLVTVSS"
fw_vl = "DIQMTQSPSSLSASVGDRVTITCRASQDVNTAVAWYQQKPGKAPKLLIYSASFLYSGVPSRFSGSRSGTDFTLTISSLQPEDFATYYCQQHYTTPPTFGQGTKVEIK"
# Kabat CDR boundaries (1-indexed, inclusive) approx for VH/VL
def diffs(a,b): 
    n=min(len(a),len(b)); return sum(x!=y for x,y in zip(a,b))
def cys_count(s): return s.count("C")
# Kabat CDR ranges (standard): H1 26-32, H2 52-56, H3 95-102 ; L1 24-28, L2 39-47, L3 89-97
def cdr_diffs(vh, vl):
    # use raw-position approximations (framework-aligned)
    h_cdrs = [(26,35),(50,65),(95,107)]
    l_cdrs = [(24,34),(39,50),(89,101)]
    hd = sum(diffs(vh[a-1:b], fw_vh[a-1:b]) for a,b in h_cdrs)
    ld = sum(diffs(vl[a-1:b], fw_vl[a-1:b]) for a,b in l_cdrs)
    return hd, ld
out=[]
for r in rows:
    vh,vl=r["vh"],r["vl"]
    hd,ld=cdr_diffs(vh,vl)
    fr_vh = diffs(vh,fw_vh)-hd
    fr_vl = diffs(vl,fw_vl)-ld
    out.append({**r, "vh_cdr_diff":hd, "vl_cdr_diff":ld, "vh_fr_diff":fr_vh, "vl_fr_diff":fr_vl, "cys_vh":cys_count(vh), "cys_vl":cys_count(vl), "mpnn_score":float(r["mpnn_score"])})
# Rank: high CDR redesign, low FR drift, low cysteines
for o in out:
    o["rank_score"] = o["vh_cdr_diff"]+o["vl_cdr_diff"] - 2*(o["vh_fr_diff"]+o["vl_fr_diff"]) - 3*(o["cys_vh"]+o["cys_vl"])
out.sort(key=lambda x:-x["rank_score"])
for o in out:
    print(f"{o['id']} cdrH={o['vh_cdr_diff']} cdrL={o['vl_cdr_diff']} frH={o['vh_fr_diff']} frL={o['vl_fr_diff']} cys={o['cys_vh']+o['cys_vl']} mpnn={o['mpnn_score']} score={o['rank_score']}")
json.dump(out, open("/home/boltzmann10/.sci/cache/scratch/rfantibody_filtered.json","w"), indent=1)
print("saved filtered")
