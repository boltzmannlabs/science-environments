from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
RUNROOT = str(root)
# ---------- COND-3: five-class benchmark CSV label-guard assembler ----------
asm = f'''#!/usr/bin/env python3
"""G1.R1 run004 output assembler with C9 five-class label guard (COND-3).

Classes (benchmark_protocol_run004.json section 2):
  a individual_within_run          - per run_004 candidate computed metrics
  b comparator_within_run          - H965/D12 scored in run_004 stack
  c comparator_published_individual - H965 published KD (source_reported)
  d screening_panel_published      - AUROC 0.76 / EF1% 7.41 (source_reported, panel scope)
  e reconstruction_published       - CDR-H3 AAR 0.317 (source_reported, aggregate scope)
  + historical_context rows (prior campaigns, never pooled)
Lint (hard): no class a/b row may carry metric AUROC/EF1%/campaign_AUC/AAR/KD;
class d/e rows must be source_reported with publication locator and computed
counterpart 'not_evaluated'; class c only H965 KD + SPR competition qualitative.
Lint failure blocks report.md release (exit 3).
"""
import csv, json, os, sys, hashlib, datetime

BASE = "{RUNROOT}"
OUT = os.path.join(BASE, "runs", "EVAL")
RES = os.path.join(BASE, "pd1_results")
PUB = "Nat Commun s41467-025-67361-9 / PMC12815924 (tFold-Ag structure-driven workflow, online Dec 2025)"

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()

rows = []

# ---- class a/b: per-record computed metrics ----
iface = {{r["candidate_id"]: r for r in csv.DictReader(open(os.path.join(OUT, "ev_iface.csv")))}}
seqm = {{r["candidate_id"]: r for r in csv.DictReader(open(os.path.join(OUT, "ev_seqmetrics.csv")))}}
gates = {{r["candidate_id"]: r for r in csv.DictReader(open(os.path.join(OUT, "ev_gateseq.csv")))}}
bz2 = {{}}
bz_path = os.path.join(OUT, "ev_boltz2_summary.json")
if os.path.exists(bz_path):
    bz2 = json.load(open(bz_path)).get("scores", {{}})

def tier_of(cid):
    sl = [r["candidate_id"] for r in csv.DictReader(open(os.path.join(RES, "shortlist.csv")))]
    return "refinement+screening" if cid in sl or cid.startswith("comparator") else "screening"

for cid, r in iface.items():
    is_comp = cid.startswith("comparator")
    cls = "comparator_within_run" if is_comp else "individual_within_run"
    b = bz2.get(cid, {{}})
    base = {{
        "record_class": cls, "record_id": cid, "tier": tier_of(cid),
        "workflow": r["workflow"], "metric": "", "value": "", "unit": "", "direction": "",
        "evidence_basis": "computed (run_004 frozen stack)",
        "source_locator": "", "notes": "",
    }}
    def add(metric, value, unit, direction, notes=""):
        rows.append({{**base, "metric": metric, "value": value, "unit": unit, "direction": direction, "notes": notes}})
    add("protenix_best_iptm", r["best_iptm"], "dimensionless", "higher", tier=tier_of(cid))
    add("protenix_best_plddt", r["best_plddt"], "pLDDT", "higher")
    add("cdr_h3l3_plddt", r["cdr_h3l3_plddt"], "pLDDT", "higher")
    add("epitope_overlap_fraction", r["epitope_overlap_fraction"], "fraction of 26-res 4ZQK PD-L1 mask", "higher",
        "CA<10A, construct i = UniProt-24; structural overlap supports competition hypothesis only")
    add("contacts_ca_lt6_pairs", r["contacts_ca_lt6_pairs"], "count", "higher")
    add("paratope_n", r["paratope_n"], "count", "higher")
    if not is_comp:
        add("n_liability_flags", gates[cid]["n_liability_flags"], "count", "fewer", gates[cid]["liability_flags"] or "none")
        add("h3_editdist_h965", seqm[cid]["h3_editdist_h965"], "edit distance", "higher")
        add("h3_editdist_d12", seqm[cid]["h3_editdist_d12"], "edit distance", "higher")
    if b:
        add("boltz2_iptm", round(b["iptm"], 4), "dimensionless", "higher", "concordance predictor; never averaged with Protenix")
        if b.get("ab_ag_pair_iptm") is not None:
            add("boltz2_ab_ag_pair_iptm", round(b["ab_ag_pair_iptm"], 4), "dimensionless", "higher")

# ---- class c: H965 published individual ----
rows.append({{"record_class": "comparator_published_individual", "record_id": "H965", "tier": "published",
    "workflow": "n/a", "metric": "KD_SP", "value": "81.6", "unit": "nM", "direction": "lower",
    "evidence_basis": "source_reported", "source_locator": PUB + ", Supplementary Table 7",
    "notes": "individual published SPR evidence; transfers to no run_004 candidate"}})
rows.append({{"record_class": "comparator_published_individual", "record_id": "H965", "tier": "published",
    "workflow": "n/a", "metric": "SPR_competition_with_PD-L1", "value": "qualitative decrease in RU with PD-L1",
    "unit": "qualitative", "direction": "n/a",
    "evidence_basis": "source_reported", "source_locator": PUB + ", SPR competition assay",
    "notes": "qualitative only"}})

# ---- class d: screening panel published ----
rows.append({{"record_class": "screening_panel_published", "record_id": "PD1_panel_745", "tier": "published panel",
    "workflow": "n/a", "metric": "AUROC", "value": "0.76", "unit": "dimensionless", "direction": "higher",
    "evidence_basis": "source_reported", "source_locator": PUB + ", virtual-screening panel (745 antibodies, 27 positives)",
    "notes": "panel-level endpoint; run_004 computed counterpart not_evaluated (no labelled panel available locally; one candidate cannot yield an AUROC)"}})
rows.append({{"record_class": "screening_panel_published", "record_id": "PD1_panel_745", "tier": "published panel",
    "workflow": "n/a", "metric": "EF1%", "value": "7.41", "unit": "enrichment factor", "direction": "higher",
    "evidence_basis": "source_reported", "source_locator": PUB + ", top-1% selection (7 selected, 2 positives)",
    "notes": "same 745-antibody panel; run_004 computed counterpart not_evaluated"}})
rows.append({{"record_class": "screening_panel_published", "record_id": "PD1_design_campaign", "tier": "published campaign analysis",
    "workflow": "n/a", "metric": "campaign_AUC", "value": "0.95", "unit": "dimensionless", "direction": "higher",
    "evidence_basis": "source_reported", "source_locator": PUB + ", designed-antibody discrimination (design campaign)",
    "notes": "distinct from the 745-panel AUROC 0.76; must not be substituted; run_004 counterpart not_evaluated"}})

# ---- class e: reconstruction published ----
rows.append({{"record_class": "reconstruction_published", "record_id": "SAbDab-22-DesignAb", "tier": "published aggregate",
    "workflow": "n/a", "metric": "CDR_H3_AAR", "value": "0.317", "unit": "fraction", "direction": "higher",
    "evidence_basis": "source_reported", "source_locator": PUB + ", epitope-informed CDR-H3 recovery aggregate (SAbDab-22-DesignAb)",
    "notes": "aggregate reconstruction endpoint; not H965-specific; not an affinity metric; run_004 counterpart not_evaluated (no declared reconstruction dataset; G2 not executed)"}})

# ---- historical_context (prior campaigns; never pooled) ----
hist = [
    ("fresh_mab_campaign_20261120T071458Z", "W2/W3 62-candidate campaign",
     "/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/task_003_pd1_framework_guided_cdr_design/runs/report.md",
     "prior campaign summary", "differs from run_004 seeds/protocols; not pooled"),
    ("repo runs 001-003", "PD1T3-* candidates (RF-Antibody/AgCDR-DiffAb+AntiBMPNN routes)",
     "/home/boltzmann10/new_agent_science_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_003_pd1_framework_guided_cdr_design/comparison.md",
     "repo comparison", "different campaign; separate labelled records only"),
]
for camp, what, path, tier, note in hist:
    h = sha(path) if os.path.exists(path) else "FILE-MISSING"
    rows.append({{"record_class": "historical_context", "record_id": camp, "tier": tier,
        "workflow": "prior", "metric": "context_reference", "value": what, "unit": "n/a", "direction": "n/a",
        "evidence_basis": "artifact_observed", "source_locator": path + " sha256=" + h,
        "notes": note + "; sha re-verified at read time" if h != "FILE-MISSING" else "MISSING PATH - check"}})

# ---- write CSV ----
os.makedirs(RES, exist_ok=True)
fields = ["record_class","record_id","tier","workflow","metric","value","unit","direction","evidence_basis","source_locator","notes"]
with open(os.path.join(RES, "benchmark_comparison.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader(); w.writerows(rows)

# ---- C9 LINT ----
errors = []
BANNED = {{"AUROC", "EF1%", "campaign_AUC", "CDR_H3_AAR", "KD", "KD_SP"}}
for r in rows:
    cls, met = r["record_class"], r["metric"]
    if cls in ("individual_within_run", "comparator_within_run") and met in BANNED:
        errors.append(f"class a/b row carries banned metric {{met}}: {{r['record_id']}}")
    if cls in ("screening_panel_published", "reconstruction_published"):
        if r["evidence_basis"] != "source_reported" or not r["source_locator"]:
            errors.append(f"class d/e row not source_reported or missing locator: {{r['record_id']}} {{met}}")
        if "not_evaluated" not in r["notes"]:
            errors.append(f"class d/e row missing not_evaluated computed counterpart note: {{met}}")
    if cls == "comparator_published_individual" and r["record_id"] != "H965":
        errors.append("class c restricted to H965")
    if r["value"] in ("", None):
        errors.append(f"empty value: {{r['record_id']}} {{met}}")
seen = set()
for r in rows:
    k = (r["record_class"], r["record_id"], r["metric"])
    if k in seen: errors.append(f"duplicate row {{k}}")
    seen.add(k)
if errors:
    print("C9 LINT FAILED:")
    for e in errors: print(" -", e)
    sys.exit(3)
n_by = {{}}
for r in rows: n_by[r["record_class"]] = n_by.get(r["record_class"], 0) + 1
print("C9 LINT PASSED;", len(rows), "rows:", json.dumps(n_by))
'''
(root/'runs/EVAL/r1_assemble_run004.py').write_text(asm)
(root/'runs/r1_run.sh').write_text(f'''#!/bin/bash
set -eu
BASE={RUNROOT}
cd "$BASE/runs/EVAL"
python3 r1_assemble_run004.py
echo R1_DONE
''')
import subprocess
r = subprocess.run(['python3','-m','py_compile',str(root/'runs/EVAL/r1_assemble_run004.py')], capture_output=True, text=True)
print('r1_assemble compile:', 'OK' if r.returncode==0 else r.stderr[:500])
r = subprocess.run(['bash','-n',str(root/'runs/r1_run.sh')], capture_output=True, text=True)
print('r1_run.sh bash -n:', 'OK' if r.returncode==0 else r.stderr[:200])
# P0 input manifest
import hashlib, json
man = {
 "node": "G1.P0 input freeze (run_004)",
 "created_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
 "inputs": [
  {"path": str(root/'inputs/stage0_sequences.fasta'), "sha256": "aa5b18a97e51dcce647ec297a12b882cb4d455cda0881864ab92bc53693ea621",
   "role": "framework+target (IGHV3-23*01+IGHJ4*02 / IGKV1-5*01+IGKJ1*01 + PD-1 Q15116 25-150)", "source": "fresh_mab_campaign_20261120T071458Z task_003 stage0 (byte-identical copy)"},
  {"path": str(root/'inputs/stage0_complex.pdb'), "sha256": "acf76ca94d8dee743692db475ed41293d993f3b4f53c60cdc04ab29d0adb2547",
   "role": "conditioning complex (Protenix seed_101/sample_0, chains H/L/A)", "source": "fresh_mab_campaign_20261120T071458Z task_003 stage0"},
  {"path": str(root/'research/sources/derived_sequences_and_analysis.json'), "sha256": hashlib.sha256((root/'research/sources/derived_sequences_and_analysis.json').read_bytes()).hexdigest(),
   "role": "framework_table1 + H965/D12 comparator sequences", "source": "prior campaign research/sources"},
  {"path": str(root/'runs/W3/inputs/prep_stage0_complex_chothia.pdb'), "sha256": "8504bd4807b801ce86cce9060f496b22f41de6679c96f3c3f10d634e2ea8ba0d",
   "role": "full Chothia construct for w3 framework check", "source": "prior campaign W3 inputs"},
 ],
 "c93_wording": "UniProt-canonical C93; 4ZQK observed SER93 is a crystal-construct artifact, not transferred (COND-4)",
 "seeds": {"diffab": 20261123, "igdesign": "2000..2031"},
 "lock": "/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock (adopted, COND-1)",
 "h965_locator": "Supplementary Table 7 (COND-8)",
}
(root/'inputs/input_manifest.json').write_text(json.dumps(man, indent=2)+'\n')
print('input_manifest.json written; P0 outputs complete')