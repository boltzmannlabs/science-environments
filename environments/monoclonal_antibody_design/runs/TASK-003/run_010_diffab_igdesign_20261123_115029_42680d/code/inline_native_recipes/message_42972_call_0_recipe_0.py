from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
RUNROOT = str(root)
# ---------- R1 part B: sequences + metrics + report ----------
b = f'''#!/usr/bin/env python3
"""G1.R1 part B: build pd1_results/designed_sequences.fasta + metrics.json + report.md."""
import csv, json, os, hashlib, datetime
BASE = "{RUNROOT}"
OUT = os.path.join(BASE, "runs", "EVAL")
RES = os.path.join(BASE, "pd1_results")
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()

man = json.load(open(os.path.join(OUT, "ev_manifest.json")))
recs = {{r["candidate_id"]: r for r in man["records"]}}
gates = {{r["candidate_id"]: r for r in csv.DictReader(open(os.path.join(OUT, "ev_gateseq.csv")))}}
iface = {{r["candidate_id"]: r for r in csv.DictReader(open(os.path.join(OUT, "ev_iface.csv")))}}
seqm = {{r["candidate_id"]: r for r in csv.DictReader(open(os.path.join(OUT, "ev_seqmetrics.csv")))}}
bz = {{}}
bzp = os.path.join(OUT, "ev_boltz2_summary.json")
if os.path.exists(bzp):
    bz = json.load(open(bzp))
sel = json.load(open(os.path.join(OUT, "ev_select_report_run004.json")))

cands = [c for c in recs if not c.startswith("comparator")]
comps = [c for c in recs if c.startswith("comparator")]

# ---- designed_sequences.fasta: unique paired candidates (both arms, gate-passers eligible) ----
with open(os.path.join(RES, "designed_sequences.fasta"), "w") as f:
    for cid in sorted(cands):
        r = recs[cid]; g = gates[cid]
        tag = "gate_pass" if g["gates_pass"] == "True" else ("gate_fail:" + g["fail_reasons"] if g["gates_pass"] == "False" else "comparator")
        f.write(f">{{cid}}_VH workflow={{r['workflow']}} h3={{g['h3_seq']}} status={{tag}}\\n{{r['vh']}}\\n")
        f.write(f">{{cid}}_VL workflow={{r['workflow']}} l3={{g['l3_seq']}} status={{tag}}\\n{{r['vl']}}\\n")

# ---- metrics.json ----
def metric_rows(cid):
    r = iface.get(cid); s = seqm.get(cid); g = gates[cid]; bb = (bz.get("scores", {{}})).get(cid, {{}})
    row = {{"candidate_id": cid, "workflow": recs[cid]["workflow"], "label": recs[cid]["label"],
           "gates_pass": g["gates_pass"], "n_liability_flags": g["n_liability_flags"], "liability_flags": g["liability_flags"]}}
    if r:
        row.update({{"best_iptm": float(r["best_iptm"]), "best_plddt": float(r["best_plddt"]),
                    "cdr_h3l3_plddt": float(r["cdr_h3l3_plddt"]) if r["cdr_h3l3_plddt"] else None,
                    "epitope_overlap_fraction": float(r["epitope_overlap_fraction"]),
                    "epitope_overlap_n": int(r["epitope_overlap_n"]),
                    "contacts_ca_lt6_pairs": int(r["contacts_ca_lt6_pairs"]),
                    "paratope_n": int(r["paratope_n"]), "paratope_h_n": int(r["paratope_h_n"]), "paratope_l_n": int(r["paratope_l_n"]),
                    "h3_in_paratope": int(r["h3_in_paratope"]), "l3_in_paratope": int(r["l3_in_paratope"]),
                    "ag_rmsd_max_vs_best": float(r["ag_rmsd_max_vs_best"]),
                    "glycan_proximal_sites": r["glycan_proximal_sites"], "n_poses": int(r["n_poses"])}})
    if s:
        row.update({{"h3_editdist_h965": int(s["h3_editdist_h965"]), "h3_editdist_d12": int(s["h3_editdist_d12"]),
                    "h3_min_editdist": int(s["h3_min_editdist"]), "vh_identity_h965": float(s["vh_identity_pct_h965"]) if s.get("vh_identity_pct_h965") else None,
                    "near_duplicate": s.get("near_duplicate", "")}})
    if bb:
        row.update({{"boltz2_iptm": bb.get("iptm"), "boltz2_ab_ag_pair_iptm": bb.get("ab_ag_pair_iptm"), "boltz2_complex_plddt": bb.get("complex_plddt")}})
    return row

arm = {{"diffab": [metric_rows(c) for c in sorted(cands) if recs[c]["workflow"] == "W3_diffab"],
        "igdesign": [metric_rows(c) for c in sorted(cands) if recs[c]["workflow"] == "W2_igdesign"]}}
def stats(vals):
    vals = sorted(v for v in vals if v is not None)
    if not vals: return None
    n = len(vals)
    return {{"n": n, "min": vals[0], "median": vals[n//2] if n % 2 else (vals[n//2-1]+vals[n//2])/2, "max": vals[-1], "mean": round(sum(vals)/n, 4)}}

metrics = {{
  "node": "task_003_pd1_framework_guided_cdr_design run_004_diffab_igdesign_comparison metrics",
  "generated_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
  "task_id": "task_003_pd1_framework_guided_cdr_design",
  "run_id": "run_004_diffab_igdesign_comparison",
  "framework_identity": {{
    "framework": "humanized IGHV3-23*01 + IGHJ4*02 FR4 / IGKV1-5*01 + IGKJ1*01 FR4 (PMC12815924 Table 1)",
    "framework_verification": "all 64 records byte-identical across 8 FR segments (ev_gateseq fr_identity_pass)",
    "permitted_changes": "CDR-H3 (H99-107 window, length 7-18) + CDR-L3 (L89-98 window, length 9-11); framework byte-protected; CDR1/2 at germline lengths",
    "c93_wording": "UniProt-canonical C93; 4ZQK observed SER93 is a crystal-construct artifact, not transferred"}},
  "provenance": {{
    "inputs": {{"stage0_sequences.fasta": "sha256:aa5b18a97e51dcce647ec297a12b882cb4d455cda0881864ab92bc53693ea621",
                "stage0_complex.pdb": "sha256:acf76ca94d8dee743692db475ed41293d993f3b4f53c60cdc04ab29d0adb2547"}},
    "seeds": {{"diffab": 20261123, "igdesign": "2000..2031"}},
    "tools": {{"design_arm_A": "DiffAb codesign_multicdrs.pt (sha256 692113b6d48810933237a200be51ea5593d8715b25ee31291e194c5dd236ed06)",
               "design_arm_B": "IgDesign ESM-2 3B LMDesign fp16 (ckpt igdesign_acvr2b_holdout.ckpt sha256 7aa8977851f6e184628a10b18417b5f53cd98be0b124c57745acc6b282c1a163)",
               "screening_refinement": "Protenix protenix_base_default_v1.0.0 (sha256 2b7d5a8b30494514fc47fd2271a16260528cdba170ba09cc112fdecd8f85ec04)",
               "concordance": "Boltz2 boltz2_conf.ckpt (sha256 090e82ac8c92f5e943fa1b39e7410a44027bea7243c0bbb3caa67a77fc1428e1), seed 37"}},
    "gpu_lock": "/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock",
    "historical_evidence": "prior campaigns referenced via benchmark_comparison.csv historical_context rows only; no pooling"}},
  "counts": {{"generated_diffab_raw": 32, "generated_diffab_unique": 32, "generated_igdesign_raw": 32, "generated_igdesign_unique": 30,
              "gate_pass": sum(1 for c in cands if gates[c]["gates_pass"] == "True"), "gate_fail": sum(1 for c in cands if gates[c]["gates_pass"] == "False"),
              "evaluated_pool_records": 48, "comparators": 2}},
  "arm_level_summary": {{
    "diffab": {{"best_iptm": stats([r.get("best_iptm") for r in arm["diffab"]]),
                "epitope_overlap_fraction": stats([r.get("epitope_overlap_fraction") for r in arm["diffab"]]),
                "cdr_h3l3_plddt": stats([r.get("cdr_h3l3_plddt") for r in arm["diffab"]])}},
    "igdesign": {{"best_iptm": stats([r.get("best_iptm") for r in arm["igdesign"]]),
                  "epitope_overlap_fraction": stats([r.get("epitope_overlap_fraction") for r in arm["igdesign"]]),
                  "cdr_h3l3_plddt": stats([r.get("cdr_h3l3_plddt") for r in arm["igdesign"]])}}}},
  "comparators_within_run": [metric_rows(c) for c in sorted(comps)],
  "candidates": [metric_rows(c) for c in sorted(cands)],
  "selection": sel,
  "missing_evidence": [
    "no affinity/KD measurement for any run_004 candidate (computational confidence scores are not affinity)",
    "no functional PD-1/PD-L1 blockade assay (epitope overlap supports a competition hypothesis only)",
    "no panel AUROC/EF (labelled 745-antibody panel not available locally; one candidate cannot yield an AUROC)",
    "no reconstruction AAR (no declared held-out reconstruction dataset; G2 not executed)",
    "fresh 4ZQK CA<10A mask recomputation not performed; mask consumed as internally consistent 26-residue list from prior verified computation"],
}}
json.dump(metrics, open(os.path.join(RES, "metrics.json"), "w"), indent=1)
print("metrics.json:", len(metrics["candidates"]), "candidates;", len(metrics["comparators_within_run"]), "comparators")
'''
Path(root/'runs/EVAL/r1_build_outputs.py').write_text(b)
import subprocess
r = subprocess.run(['python3','-m','py_compile',str(root/'runs/EVAL/r1_build_outputs.py')],capture_output=True,text=True)
print('compile:', 'OK' if r.returncode==0 else r.stderr[-400:])
# update r1_run.sh to run all three parts
(root/'runs/r1_run.sh').write_text(f'''#!/bin/bash
set -eu
BASE={RUNROOT}
cd "$BASE/runs/EVAL"
python3 r1_assemble_run004.py
python3 r1_build_outputs.py
echo R1_DONE
''')
print('r1_run.sh updated')