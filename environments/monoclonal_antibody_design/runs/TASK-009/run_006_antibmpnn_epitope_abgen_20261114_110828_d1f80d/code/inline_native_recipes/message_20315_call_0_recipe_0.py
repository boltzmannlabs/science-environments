import csv, json, itertools
RUN = "/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_001_antibmpnn_matched"
OUTD = RUN + "/outputs_antibmpnn_run2"
rows = list(csv.DictReader(open(OUTD + "/antibmpnn_results.csv")))
print("columns:", list(rows[0].keys()))
print("n rows:", len(rows))

REF_VH = "SMEVQLLESGGGLVSPGGSLRLSCAASGFTFSYYYMGWVRQAPGKGLEWVSGISPSSGYTYYADSVKGRFTISRDNSKNTLYLQMNSLRAEDTAVYYCARYYYGYYYSHMDYWGQGTLVTVSS"
REF_VL = "DIQMTQSPSSLSASVGDRVTITCRASQSISSYLNWYQQKPGKAPKLLIYAASSLQSGVPSRFSGSGSGTDFTLTISSLQPEDFATYYCQQSRSGLHTFGQGTKLEIK"

# 1. pairwise uniqueness of the 40 rows
pairs = [(r["heavy_chain"], r["light_chain"]) for r in rows]
uniq = set(pairs)
print("unique (H,L) pairs among 40 rows:", len(uniq))
for (h, l) in itertools.islice(uniq, 3):
    print(" len H", len(h), "len L", len(l))

# 2. alignment of first candidate H vs ref variants
h0 = pairs[0][0]; l0 = pairs[0][1]
print("\ncand0 H len", len(h0), "first 40:", h0[:40])
print("ref  VH len", len(REF_VH), "first 40:", REF_VH[:40])
print("cand0 L == ref VL?", l0 == REF_VL)

# scan every shift: count mismatches of h0 vs REF_VH[s:]
for s in range(0, 6):
    a, b = h0, REF_VH[s:]
    mm = sum(1 for x, y in zip(a, b) if x != y)
    print(f"shift {s}: len {len(a)} vs {len(b)}, mismatches {mm}")

# where do cand0 H and REF_VH[2:] actually differ?
a, b = h0, REF_VH[2:]
diffpos = [i+1 for i, (x, y) in enumerate(zip(a, b)) if x != y]
print("\ncand0 H vs REF_VH[2:]: n diffs", len(diffpos))
print("diff positions (platform num):", diffpos)
