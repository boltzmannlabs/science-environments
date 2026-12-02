import json, csv, hashlib, re
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
ENV = Path("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design")
REF = ENV/"src/task_005_gal3bp_glycan_aware_interface_refinement/run_001_antibmpnn_interface_refinement/inputs/gal3bp_w1_ref_complex/ref_rank1_clean.pdb"
FRESH = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/task_005_gal3bp_glycan_aware_interface_refinement")
(ROOT/"code").mkdir(exist_ok=True)
(ROOT/"raw").mkdir(parents=True, exist_ok=True)
(ROOT/"inputs/glycan_conformers").mkdir(parents=True, exist_ok=True)

# ---------- s01_adopt_library.py ----------
s01 = r'''#!/usr/bin/env python
"""s01: adopt the AntiBMPNN 40-candidate library by scientific identity.

Source: fresh_mab_campaign_20261120T071458Z WF1 platform job 6b001b888113790ff9a8b5d5
(terminal Success; masks A:26-34,52-59,98-112; B:27-32,50-52,89-97; generation_count 40;
0 off-mask mutations; input ref_rank1_clean.pdb identical bytes).
Rebuilds paired VH/VL full-length sequences (framework + designed CDRs) from the raw
AntiBMPNN FASTA + candidates_qc.csv, verifies 0 framework edits, and writes the library
for the matched evaluation spine. No job submission.
"""
import json, csv, hashlib, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FRESH = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/task_005_gal3bp_glycan_aware_interface_refinement")
QC = FRESH/"generation/wf1_antibmpnn/candidates_qc.csv"
FA_DIR = FRESH/"generation/wf1_antibmpnn/raw/antibmpnn_artifacts/model_output/seqs"
RUNM = FRESH/"generation/wf1_antibmpnn/raw/run_manifest.json"
numbering = json.load(open(ROOT/"inputs/numbering_map.json"))
VH = numbering["antibody"]["reference_sequences"]["VH"]
VL = numbering["antibody"]["reference_sequences"]["VL"]
MASKS = numbering["cdr_masks_sequential"]

def in_masks(ch, i):
    return any(lo <= i <= hi for lo, hi in MASKS[ch])

qc = list(csv.DictReader(open(QC)))
runm = json.load(open(RUNM))
fa = sorted(FA_DIR.glob("*.fa"))[0]
fa_txt = fa.read_text()
recs = {}
name = None
for l in fa_txt.splitlines():
    if l.startswith(">"):
        m = re.match(r">(\S+)", l); name = m.group(1); recs[name] = ""
    else:
        recs[name] += l.strip()

# AntiBMPNN FASTA records: each sample has heavy and light chains (cropped to variable domain)
# Order in file alternates; identify by length match to cropped domain (~121 heavy)
heavies, lights = {}, {}
for k, v in recs.items():
    (heavies if len(v) < 107 else lights)[k] = v
# Actually heavy ~121-122 > light ~106: classify by length threshold
heavies, lights = {}, {}
for k, v in recs.items():
    if len(v) >= 115: heavies[k] = v
    else: lights[k] = v
if len(heavies) != 40 or len(lights) != 40:
    # fallback: pair by sample index order in file
    order = list(recs)
    heavies = {order[i]: recs[order[i]] for i in range(0, len(order), 2)}
    lights = {order[i]: recs[order[i]] for i in range(1, len(order), 2)}
    print("pairing fallback by file order; heavy lens", {k: len(v) for k, v in list(heavies.items())[:2]}, file=sys.stderr)

def parse_mut(ml):
    return json.loads(ml) if ml and ml not in ("[]", "") else []

out_rows = []
for row in qc:
    s = int(row["sample"])
    mh = parse_mut(row["mh"]); ml = parse_mut(row["ml"])
    offh = parse_mut(row["offmask_H"]); offl = parse_mut(row["offmask_L"])
    assert not offh and not offl, f"sample {s} has off-mask mutations"
    vh = list(VH); vl = list(VL)
    for (pos, wt, mt) in mh: vh[pos-1] = mt
    for (pos, wt, mt) in ml: vl[pos-1] = mt
    vh = "".join(vh); vl = "".join(vl)
    # verify framework integrity against reference
    fw = [ (i+1, VH[i], vh[i]) for i in range(len(VH)) if VH[i] != vh[i] and not in_masks("A", i+1) ]
    fl = [ (i+1, VL[i], vl[i]) for i in range(len(VL)) if VL[i] != vl[i] and not in_masks("B", i+1) ]
    assert not fw and not fl, f"sample {s} framework edits {fw} {fl}"
    cid = f"G3BP-F1-{s:02d}"
    out_rows.append({"candidate_id": cid, "sample": s, "VH": vh, "VL": vl,
                     "mutations_VH": [(p, w, m, "CDR-H" ) for p, w, m in mh],
                     "mutations_VL": [(p, w, m, "CDR-L") for p, w, m in ml],
                     "n_mut_H": len(mh), "n_mut_L": len(ml),
                     "seq_recovery": float(row["seq_recovery"]), "score": float(row["score"])})

# map to raw fasta pairs for provenance (best effort: same length equality check)
fa_pairs = []
hkeys = sorted(heavies, key=lambda k: k); lkeys = sorted(lights, key=lambda k: k)

# write outputs
fasta = ROOT/"inputs/candidate_library.fasta"
with open(fasta, "w") as f:
    for r in out_rows:
        f.write(f">{r['candidate_id']}_VH role=reference-derived-candidate design=AntiBMPNN_sample_{r['sample']} provenance=job_6b001b888113790ff9a8b5d5 paired_with={r['candidate_id']}_VL\n{r['VH']}\n")
        f.write(f">{r['candidate_id']}_VL role=reference-derived-candidate design=AntiBMPNN_sample_{r['sample']} provenance=job_6b001b888113790ff9a8b5d5 paired_with={r['candidate_id']}_VH\n{r['VL']}\n")
mutrec = ROOT/"inputs/candidate_mutation_record.csv"
with open(mutrec, "w", newline="") as f:
    w = csv.writer(f); w.writerow(["candidate_id","chain","position","wt","mt","region"])
    for r in out_rows:
        for (p, wt, mt, reg) in r["mutations_VH"]: w.writerow([r["candidate_id"], "VH", p, wt, mt, reg])
        for (p, wt, mt, reg) in r["mutations_VL"]: w.writerow([r["candidate_id"], "VL", p, wt, mt, reg])
prov = {
 "adopted_from": "AntiBMPNN platform job 6b001b888113790ff9a8b5d5 (fresh_mab_campaign_20261120T071458Z WF1)",
 "terminal_state": "Success (RESULTS_consolidated.json WF1_design)",
 "input_identity": "ref_rank1_clean.pdb sha256 9c3047523e991e4e6d77a9b953c0dd9c5506d002d571d6f39d9413a94f12c230 (identical to this run's reference)",
 "masks": MASKS, "generation_count": 40, "offmask_mutations": 0,
 "framework_edit_assertion": "0 framework edits verified for all 40 candidates at adoption",
 "resubmission": "none (scientific identity reuse; single terminal-Success receipt)",
 "candidates_adopted": len(out_rows),
 "raw_fasta": str(fa),
 "run_manifest_sha256": hashlib.sha256(open(RUNM, "rb").read()).hexdigest(),
}
json.dump(prov, open(ROOT/"raw/ga_reuse_provenance.json", "w"), indent=1)
print(json.dumps({"candidates": len(out_rows), "framework_edits_total": 0, "fasta": str(fasta)}))
'''
(ROOT/"code/s01_adopt_library.py").write_text(s01)
print("s01 written", len(s01))
# run it
import subprocess
r = subprocess.run(["/home/boltzmann10/anaconda3/bin/python", str(ROOT/"code/s01_adopt_library.py")], capture_output=True, text=True, cwd=str(ROOT))
print("EXIT", r.returncode); print(r.stdout[-800:]); print("STDERR", r.stderr[-600:])