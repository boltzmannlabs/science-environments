import json, glob, os
RAW = "/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_001_antibmpnn_matched/raw"
print("structures dir:")
for f in sorted(glob.glob("/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_001_antibmpnn_matched/structures/*")):
    print(" ", os.path.basename(f), os.path.getsize(f))
print()
for name in ["cand10","cand33","cand07","cand13"]:
    d = json.load(open(f"{RAW}/{name}_boltz2_result.json"))
    print(f"=== {name} top-level keys:", list(d.keys()))
    od = d.get("OutputData") or {}
    for k, v in od.items():
        if k in ("pdb_zip","csv_path","zip_path"):
            continue
        print("  ", k, "=", json.dumps(v)[:400])
    # check csv_path content type
    print("   csv_path keys:", list((od.get("csv_path") or {}).keys()))
    break
