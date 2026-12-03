import json
E="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_001_antibmpnn_matched"
d=json.load(open(f"{E}/inputs/imgt_numbering.json"))
for chain in ("VH","VL"):
    rows=d[chain]
    print(chain, "n_rows:", len(rows), "| linear range:", min(r["linear"] for r in rows), "-", max(r["linear"] for r in rows),
          "| imgt max:", max(r["imgt"] for r in rows))
    # IMGT CDR windows -> linear positions of non-gap residues
    for cdr,(lo,hi) in {"CDR1":(27,38),"CDR2":(56,65),"CDR3":(105,117)}.items():
        pos=[r["linear"] for r in rows if lo<=r["imgt"]<=hi]
        print(f"  {cdr} imgt {lo}-{hi} -> linear {min(pos)}-{max(pos)} (n={len(pos)})" if pos else f"  {cdr}: none")
# check VL linear is VL-local (starts at 1) or scFv-linear
vl=d["VL"]; print("VL first rows:", vl[:3])
