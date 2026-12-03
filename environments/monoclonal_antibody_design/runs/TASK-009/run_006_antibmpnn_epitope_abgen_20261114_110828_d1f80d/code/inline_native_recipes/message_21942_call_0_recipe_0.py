import csv
p = "/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_002_igdesign_local/raw/igdesign_run002_results.csv"
rows = list(csv.DictReader(open(p)))
print("rows:", len(rows), "cols:", list(rows[0].keys()) if rows else None)
# reference VH (121, SM stripped)
REF_VH = "EVQLLESGGGLVSPGGSLRLSCAASGFTFSYYYMGWVRQAPGKGLEWVSGISPSSGYTYYADSVKGRFTISRDNSKNTLYLQMNSLRAEDTAVYYCARYYYGYYYSHMDYWGQGTLVTVSS"
mask = set()
for a, b in [(25,32),(50,57),(96,109)]:
    mask.update(range(a, b+1))
best = None
diffs = []
for r in rows:
    seq = r.get("sequence") or r.get("designed_sequence") or r.get("seq")
    if not seq or len(seq) != 121:
        # find a 121-length field
        for v in r.values():
            if v and len(v) == 121 and set(v) <= set("ACDEFGHIKLMNPQRSTVWY"):
                seq = v; break
    if not seq:
        continue
    d = sum(1 for i in range(121) if seq[i] != REF_VH[i])
    dout = sum(1 for i in range(121) if seq[i] != REF_VH[i] and i not in mask)
    diffs.append((d, dout, r.get("score") or r.get("lm_score") or r.get("pmpnn_score"), seq[:20]))
print("sequences parsed:", len(diffs))
ok = [x for x in diffs if x[1] == 0]
print("framework-identical (all diffs in CDR mask):", len(ok), "/", len(diffs))
for x in sorted(diffs)[:3]:
    print("  diffs=%d out-of-mask=%d score=%s" % x[:3])
