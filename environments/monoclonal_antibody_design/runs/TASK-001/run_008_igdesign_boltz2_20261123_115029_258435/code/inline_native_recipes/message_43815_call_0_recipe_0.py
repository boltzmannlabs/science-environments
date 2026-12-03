import subprocess, re
from pathlib import Path
RUN = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution/run_002_igdesign_codesign")
src = RUN/"raw/ev0_reference_records/boltz_run_attempt3/boltz_results_reference_trimer/predictions/reference_trimer/reference_trimer_model_0.pdb"
dst = RUN/"raw/prodigy_pairs/REFERENCE_VH_HER2.pdb"
keep = {"H", "C"}
with open(src) as f, open(dst, "w") as o:
    for l in f:
        if l.startswith(("ATOM", "HETATM")) and l[21] not in keep:
            continue
        if l.startswith(("ATOM", "HETATM", "TER", "END")):
            o.write(l)
        elif l.startswith("END"):
            o.write(l)
# ensure single END
txt = dst.read_text()
if not txt.rstrip().endswith("END"):
    dst.write_text(txt + "END\n")
print("pair pdb written:", dst.stat().st_size, "bytes; chains:", sorted({l[21] for l in open(dst) if l.startswith('ATOM')}))
r = subprocess.run(["/home/boltzmann10/anaconda3/envs/struct-filter/bin/prodigy", str(dst)], capture_output=True, text=True)
print("RC:", r.returncode)
print(r.stdout[-1500:])
print("ERR:", r.stderr[-300:])
