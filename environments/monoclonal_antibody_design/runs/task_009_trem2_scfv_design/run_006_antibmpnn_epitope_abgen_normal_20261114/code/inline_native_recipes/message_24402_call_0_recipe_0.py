import csv, hashlib
from pathlib import Path
B = Path("/home/boltzmann10/science-environments/environments/antibody_design")
T = "task_009_trem2_scfv_design"; RUN = "run_003_epitope_abgen_local"
RES = B / f"results/{T}/{RUN}"; SRC = B / f"src/{T}/{RUN}"
ER = SRC / "inputs/execution_records"
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
inv_p = ER/"run_files.csv"
rows = list(csv.DictReader(open(inv_p)))
n = 0
for r in rows:
    p = r["path"]
    fp = (RES / p[len("@results/"):]) if p.startswith("@results/") else (SRC / p)
    if fp.is_file():
        h = sha(fp)
        if r["sha256"] != h:
            r["sha256"] = h; r["bytes"] = str(fp.stat().st_size); n += 1; print("refreshed:", p)
    elif p.startswith("@src/"):
        fp2 = B / p[len("@"):]
        if fp2.is_file():
            h = sha(fp2)
            if r["sha256"] != h:
                r["sha256"] = h; r["bytes"] = str(fp2.stat().st_size); n += 1; print("refreshed:", p)
with open(inv_p, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
print("updated", n)
