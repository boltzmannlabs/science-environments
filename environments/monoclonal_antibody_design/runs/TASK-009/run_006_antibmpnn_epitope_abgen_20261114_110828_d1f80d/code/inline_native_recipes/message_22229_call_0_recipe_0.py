import json, os, subprocess, datetime
BASE = "/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_002_igdesign_local"
run = {
  "run_id": "run_002_igdesign_local",
  "task_id": "task_009_trem2_scfv_design",
  "status": "completed",
  "description": "Local IgDesign heavy-CDR123 redesign (fp16 memory-safe inference) conditioned on paired VL + TREM2, evaluated with matched Boltz2 complex predictions",
  "created_utc": "2026-11-16T05:03:00Z",
  "completed_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
  "tools_used": [
    {"tool": "IgDesign (local, acvr2b holdout checkpoints, fp16 protocol)", "source": "local", "purpose": "H-CDR123 redesign, 100 samples"},
    {"tool": "Boltz2", "source": "boltzmann", "docs": ["6afb36537fc9c7f56da826c9", "6afb369d7426d09ad749d1d1", "6afb36addc1d60e5b460113a", "6afb36d975ff2e0d02e6eb96"],
     "note": "void submissions not used: 6afb361edc1d60e5b4601119 (scrambled assembly), 6afb36c5ef7b50fcff15bdfd (candidate mix-up)"}
  ],
  "outcome": {
    "n_generated": 100, "n_gates_pass": 95, "n_unique": 95,
    "top4_evaluated": ["cand001", "cand019", "cand067", "cand016"],
    "best": {"candidate": "cand067", "iptm": 0.8648, "ptm": 0.9198, "complex_plddt": 0.9182, "doc": "6afb36addc1d60e5b460113a"},
    "reference_control": {"iptm": 0.8987, "ptm": 0.9316, "complex_plddt": 0.9424},
    "erratum": "All 4 Boltz2 evaluations ran on as-submitted sequences with reference H2 (designed S54G lost in transcription); see report.md ERRATUM and raw/sequence_verification.json."
  },
  "artifact_links": {
    "report": "report.md", "sequences": "designed_sequences.fasta", "shortlist": "shortlist.csv",
    "metrics": "metrics.json", "evaluation": "raw/evaluation_table.csv",
    "verification": "raw/sequence_verification.json", "structures": "structures/",
    "code": "src/task_009_trem2_scfv_design/run_002_igdesign_local/code/",
    "inputs": "src/task_009_trem2_scfv_design/run_002_igdesign_local/inputs/"
  }
}
json.dump(run, open(BASE + "/run.json", "w"), indent=1)
# CHECKSUMS
lines = []
for root, _, files in os.walk(BASE):
    for f in sorted(files):
        if f == "CHECKSUMS.sha256": continue
        p = os.path.join(root, f)
        h = subprocess.run(["sha256sum", p], capture_output=True, text=True).stdout.split()[0]
        lines.append(f"{h}  {os.path.relpath(p, BASE)}")
open(BASE + "/CHECKSUMS.sha256", "w").write("\n".join(sorted(lines)) + "\n")
v = subprocess.run(["sha256sum", "-c", "CHECKSUMS.sha256"], cwd=BASE, capture_output=True, text=True)
print("run.json written;", v.stdout.count("OK"), "files checksum-OK")
