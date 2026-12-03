import json, csv, os

ROOT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign"
fxi = f"{ROOT}/fxi_results"

print("=== bundle files ===")
for f in sorted(os.listdir(fxi)):
    print(f"  {f:32s} {os.path.getsize(os.path.join(fxi, f)):>8d} B")

m = json.load(open(f"{fxi}/metrics.json"))
print("\nmetrics.json scrmisd keys:", list(m["scrmisd"].keys()))
print("  n_candidates:", m["scrmisd"]["n_candidates"], " best:", m["scrmisd"]["best_hcdr3_candidate"]["id"])

rows = list(csv.DictReader(open(f"{fxi}/benchmark_comparison.csv")))
computed = [r for r in rows if r["status"] == "computed" and r["metric"].startswith("scRMSD")]
print(f"\nbenchmark_comparison.csv: {len(rows)} rows, {len(computed)} computed scRMSD rows")

rep = open(f"{fxi}/report.md").read()
print("report.md:", len(rep), "chars; PENDING gone:", "PENDING" not in rep)
print("  has computed table:", "| task014_hcdr3_000 | 0.435 |" in rep)

# structures on disk
st = f"{ROOT}/boltz2_structures"
dirs = sorted(os.listdir(st))
pdbs = [d for d in dirs if os.path.isfile(f"{st}/{d}/boltz_pdb/1_model_0.pdb")]
print(f"\nboltz2_structures: {len(pdbs)} PDBs present ({', '.join(pdbs[:3])}...)")