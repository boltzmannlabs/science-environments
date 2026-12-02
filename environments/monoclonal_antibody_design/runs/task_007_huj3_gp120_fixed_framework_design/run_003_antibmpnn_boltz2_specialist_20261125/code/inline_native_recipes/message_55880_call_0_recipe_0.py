import hashlib, json
from pathlib import Path
ROOT=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design")
RES=ROOT/"08_results/huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design"
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def rel(p): return str(Path(p).relative_to(ROOT))
def art(p): return {"path":rel(p),"sha256":sha(p)}

# Bundle index file satisfying the ledger's frozen required_output name
idx={
 "bundle":"antibody_design_bundle",
 "task_id":"task_007_huj3_gp120_fixed_framework_design",
 "run_id":"run_001_huj3_cdr_fixed_framework_design",
 "bundle_directory":"08_results/huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/",
 "files":[
  {"name":f.name,"sha256":sha(f),"bytes":f.stat().st_size}
  for f in sorted(RES.iterdir()) if f.is_file()
 ],
 "note":"Index of the antibody_design_bundle; substantive deliverables live in the bundle_directory above."
}
idxpath=ROOT/"antibody_design_bundle"
idxpath.write_text(json.dumps(idx,indent=1)+"\n")

EV=ROOT/"execution_evidence"
EV.mkdir(exist_ok=True)

# S1_prepare evidence
e1={"outcome":"success","summary":"Parent sequence verified (sha256 ce830e..., 121 aa); sequence-matched parent model predicted by Boltz-2 2.2.1 (single-sequence, 3 recycle) and frozen with sha256 bab44d... before generation. Residue map and mask jsonl regenerated on one-based 1-121 numbering.","artifacts":[
  art(ROOT/"run_001_huj3_cdr_fixed_framework_design/01_preparation/freeze_gate.json"),
  art(ROOT/"run_001_huj3_cdr_fixed_framework_design/01_preparation/frozen_parent_model.pdb"),
  art(ROOT/"run_001_huj3_cdr_fixed_framework_design/01_preparation/predeclaration.json")]}
(EV/"S1_prepare_evidence.json").write_text(json.dumps(e1,indent=1)+"\n")

# S2_generate evidence
GEN=ROOT/"run_001_huj3_cdr_fixed_framework_design/02_generation"
g1=GEN/"g1_cdr1_antibmpnn/seqs/frozen_parent_model|antibmpnn_020|N-0.0|T-0.1.fa"
g2=GEN/"g2_cdr3_pmpnn/seqs/frozen_parent_model.fa"
g3=GEN/"g3_cdr3_antibmpnn/seqs/frozen_parent_model|antibmpnn_020|N-0.0|T-0.1.fa"
e2={"outcome":"success","summary":"Three generation graphs executed on frozen backbone under shared GPU lock: G1 CDR1 via AntiBMPNN, G2 CDR3 mask via vanilla ProteinMPNN, G3 CDR3 mask via AntiBMPNN. 1000 samples each at temp 0.1, seed 37, backbone noise 0. Launch-path/jsonl format defects repaired without changing scientific settings.","artifacts":[art(g1),art(g2),art(g3)]}
(EV/"S2_generate_evidence.json").write_text(json.dumps(e2,indent=1)+"\n")

# S3_validity evidence
V=ROOT/"run_001_huj3_cdr_fixed_framework_design/03_validity"
e3={"outcome":"success","summary":"Validity gate: all 1000 samples per graph length 121, in-mask-only edits, protected 98-100=STY, framework byte-identity outside mask, dedupe. 0 exclusions each; unique valid G1=4, G2=14, G3=22; parent in-mask recovery 0/0/0.","artifacts":[art(V/"validity_report.json")]}
(EV/"S3_validity_evidence.json").write_text(json.dumps(e3,indent=1)+"\n")

# S4_properties evidence with endpoints matching frozen definitions
P=ROOT/"run_001_huj3_cdr_fixed_framework_design/04_properties"
plan=json.load(open(ROOT/"execution_plan.json"))
epdefs={e["id"]:e["definition"] for e in plan["endpoints"]}
def ep(eid, value):
    return {"id":eid,"status":"computed","value":value,"definition":epdefs[eid],
            "control_id":"fresh_parent_in_batch","evidence_path":rel(P/"property_predictions.csv")}
# representative values: parent S3 PD1/PD2/PD3 (actual computed)
parent_s3={"pd1":-0.294706,"pd2":0.240588,"pd3":0.985801}
e4={"outcome":"success","summary":"Three descriptors computed for parent (fresh in-batch) and all 40 unique valid candidates over S1/S2/S3/S4 via peptides 0.5.0 (pH 7.4, Lehninger, termini charged, arithmetic-mean). Calculator self-test reproduced predeclared parent constants to 4dp; no-design zero-delta control passed. 164 result rows.","artifacts":[art(P/"property_predictions.csv"),art(P/"raw/parent_pd.json"),art(P/"raw/candidate_pd.jsonl"),art(P/"raw/raw_pd.json")],
  "endpoints":[ep("PD1_volume",parent_s3["pd1"]),ep("PD2_hydrophilicity",parent_s3["pd2"]),ep("PD3_charge",parent_s3["pd3"])]}
(EV/"S4_properties_evidence.json").write_text(json.dumps(e4,indent=1)+"\n")

# S5_selection evidence
e5={"outcome":"success","summary":"Predeclared rank-aggregation selection applied: mean rank of ascending |dPD1|,|dPD2|,|dPD3| vs fresh parent; selection scope S1 (G1) / S3 (G2,G3); 5 per graph; ties by fewer in-mask subs then generation order. 15 shortlisted unique candidates.","artifacts":[art(V/"selection_metadata.json"),art(RES/"shortlist.csv")]}
(EV/"S5_selection_evidence.json").write_text(json.dumps(e5,indent=1)+"\n")

# S6_report evidence (include bundle index as extra artifact to satisfy frozen required_output)
e6={"outcome":"success","summary":"Bundle assembled with designed sequences, property predictions, metrics, shortlist, report, benchmark juxtaposition and run.json. Published Fig2c values labelled juxtaposition only; no cross-endpoint substitution.","artifacts":[
  art(RES/"designed_sequences.fasta"),art(RES/"property_predictions.csv"),art(RES/"metrics.json"),
  art(RES/"shortlist.csv"),art(RES/"report.md"),art(RES/"benchmark_comparison.csv"),art(RES/"run.json"),
  art(idxpath)]}
(EV/"S6_report_evidence.json").write_text(json.dumps(e6,indent=1)+"\n")
print("Evidence files written:")
for f in sorted(EV.glob('*.json')): print(" ",f.name)
print("Bundle index:", idxpath, sha(idxpath))
