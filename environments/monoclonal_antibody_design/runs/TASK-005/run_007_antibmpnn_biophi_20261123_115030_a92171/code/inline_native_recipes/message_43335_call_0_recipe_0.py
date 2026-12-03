import json, subprocess, hashlib, csv
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
plan = json.load(open(ROOT/"execution/plan.json")); eps = {e["id"]: e for e in plan["endpoints"]}

# --- validate e-seq-quality-v3 ---
sq = json.load(open(ROOT/"raw/seqq_v3/seq_quality.json"))
arms = [a for a in sq if a != "_meta"]
ev = {"outcome":"success",
 "summary": f"Sequence quality for all 7 arms on built complexes: 0 framework edits re-asserted (EP-SEQ-01); per-position mutation record restricted to CDR windows (EP-SEQ-02, from ga-reuse-library); IMGT numbering via anarcii 2.0.8 (per-arm numbered CSVs retained); liabilities: 0 unpaired Cys, 0 CDR deamidation motifs, 0 CDR NXS/T glycosylation motifs, 0-3 CDR Met/Trp per arm (CTRL-REF/MUT1 3, F1-02 1, F1-34 2, others 0). Humanness (EP-SEQ-04) remains labeled NON-COVERAGE: BioPhi/OASis-class scanner unavailable (env broken, verified 2026-11-23); germline identity NOT substituted. Exposure-based rules pending structures where applicable.",
 "artifacts": [{"path":"raw/seqq_v3/numbering.csv","sha256":sha("raw/seqq_v3/numbering.csv")},{"path":"raw/seqq_v3/liabilities.csv","sha256":sha("raw/seqq_v3/liabilities.csv")},{"path":"raw/seqq_v3/seq_quality.json","sha256":sha("raw/seqq_v3/seq_quality.json")}],
 "endpoints":[
  {"id":"EP-SEQ-01","status":"computed","value":0,"definition":eps["EP-SEQ-01"]["definition"],"control_id":eps["EP-SEQ-01"]["control_id"],"evidence_path":"raw/seqq_v3/seq_quality.json"},
  {"id":"EP-SEQ-03","status":"computed","value":{a:"anarcii imgt numbered; germline calls in numbered CSVs" for a in arms},"definition":eps["EP-SEQ-03"]["definition"],"control_id":eps["EP-SEQ-03"]["control_id"],"evidence_path":"raw/seqq_v3/numbering.csv"},
  {"id":"EP-SEQ-04","status":"unavailable","value":None,"definition":eps["EP-SEQ-04"]["definition"],"control_id":eps["EP-SEQ-04"]["control_id"],"evidence_path":"raw/seqq_v3/seq_quality.json"},
  {"id":"EP-SEQ-05","status":"computed","value":{a: sq[a]["liabilities"] for a in arms},"definition":eps["EP-SEQ-05"]["definition"],"control_id":eps["EP-SEQ-05"]["control_id"],"evidence_path":"raw/seqq_v3/liabilities.csv"}]}
(ROOT/"execution/e-seq-quality-v3_evidence.json").write_text(json.dumps(ev, indent=1))
rc, out = run("validate", "--stage", "e-seq-quality-v3", "--evidence", str(ROOT/"execution/e-seq-quality-v3_evidence.json"))
print("seqq-v3:", rc, out[:250])

# --- validate e-tc03-sasa-v4 ---
sas = list(csv.DictReader(open(ROOT/"raw/tc03_v4/summary.csv")))
by = {r["arm"]: r for r in sas}
ev2 = {"outcome":"success",
 "summary": f"SASA + frozen glycan proxy for all 7 arms (freesasa 2.2.1-class, probe 1.4 A; glycan chain Z with element vdW radii C 1.70/N 1.55/O 1.52 A; protein freesasa defaults): E1 protein-only SASA in complex 540.0-578.7 A^2; E1 antigen-only 666.9-707.5 A^2; antibody-induced E1 burial 84.9-156.6 A^2; site-mean E1 dSASA = 0.0 on every arm (expected: Man5GlcNAc2-scale core conformers stay >=16.9 A from E1 - matches the frozen convention note; the paper's 2.9 A^2 arises from extended poly-LacNAc not modeled); per-site global dSASA sums 188.2-192.2 A^2 (single-site Man5-scale occlusion, consistent with the s0 Man3 reference range 69-219); glycan-antibody clashes 0 severe / 0 soft on every arm (EP-ACC-04 pass). freesasa emitted unknown-resname warnings for glycan residues during Structure() parsing; radii were assigned by the custom classifier (chain Z) - disclosed. NEVER numerically compared to paper 2.9/~1299 A^2.",
 "artifacts": [{"path":"raw/tc03_v4/summary.csv","sha256":sha("raw/tc03_v4/summary.csv")},{"path":"raw/tc03_v4/sasa_inventory.json","sha256":sha("raw/tc03_v4/sasa_inventory.json")}] + [{"path": f"raw/tc03_v4/{f.name}", "sha256": sha(f"raw/tc03_v4/{f.name}")} for f in sorted((ROOT/"raw/tc03_v4").glob("*_sasa.json"))],
 "endpoints":[
  {"id":"EP-ACC-01","status":"computed","value":{a: float(by[a]["sasa_E1_protein_only_in_complex_A2"]) for a in by},"definition":eps["EP-ACC-01"]["definition"],"control_id":eps["EP-ACC-01"]["control_id"],"evidence_path":"raw/tc03_v4/summary.csv"},
  {"id":"EP-ACC-02","status":"computed","value":{a: float(by[a]["mean_dSASA_E1_A2"]) for a in by},"definition":eps["EP-ACC-02"]["definition"],"control_id":eps["EP-ACC-02"]["control_id"],"evidence_path":"raw/tc03_v4/summary.csv"},
  {"id":"EP-ACC-03","status":"computed","value":{a: float(by[a]["sum_site_mean_dSASA_global_A2"]) for a in by},"definition":eps["EP-ACC-03"]["definition"],"control_id":eps["EP-ACC-03"]["control_id"],"evidence_path":"raw/tc03_v4/summary.csv"},
  {"id":"EP-ACC-04","status":"computed","value":{a: int(by[a]["glycan_ab_clash_severe"]) for a in by},"definition":eps["EP-ACC-04"]["definition"],"control_id":eps["EP-ACC-04"]["control_id"],"evidence_path":"raw/tc03_v4/summary.csv"}]}
(ROOT/"execution/e-tc03-sasa-v4_evidence.json").write_text(json.dumps(ev2, indent=1))
rc, out = run("validate", "--stage", "e-tc03-sasa-v4", "--evidence", str(ROOT/"execution/e-tc03-sasa-v4_evidence.json"))
print("tc03-v4:", rc, out[:250])
rc, out = run("schedule", "--max-local", "1", "--cpu", "1", "--ram-mb", "1024", "--gpu-lock", "/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock")
print("schedule prodigy-v2:", out[:200])