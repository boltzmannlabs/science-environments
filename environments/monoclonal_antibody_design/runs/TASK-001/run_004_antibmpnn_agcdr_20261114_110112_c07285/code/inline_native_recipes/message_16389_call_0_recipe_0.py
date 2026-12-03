import json, os

ENV = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
TASK = "task_001_her2_trastuzumab_interaction_optimization"

cfg1 = {
  "task_id": TASK,
  "run_id": "run_001_antibmpnn_matched",
  "workflow_id": "wf_antibmpnn_fixed_backbone_cdr",
  "status": "in_progress",
  "lineage": {"parent": None, "derived_from": "PDB 1N8Z (sha256 ed934d36...)", "historical_components": []},
  "task_requirements": {
    "objective": "Reference-guided interaction optimization of trastuzumab Fv against HER2 ECD",
    "constraints": [
      "CDR-only edits; framework, disulfides, VH/VL pairing protected",
      "Reference and candidates evaluated under identical construct and preparation",
      "Published optimized sequences kept as comparison controls only"
    ],
    "metrics": ["interaction score (Prodigy Kd pred + Boltz2 ipTM)", "structural quality (CDR pLDDT, clashes)", "binding-region retention (epitope contact recovery)", "candidate quality (dedupe, liabilities)"]
  },
  "input_inventory": {
    "1n8z.pdb": {"path": "src/%s/run_001_antibmpnn_matched/inputs/1n8z.pdb" % TASK, "sha256": "ed934d36503335c6764b08880f9e50933d99eb13b9bf145339cfcaee150eb21e", "provenance": "RCSB files.rcsb.org/download/1N8Z.pdb"},
    "complex_fv_her2.pdb": {"path": "src/%s/run_001_antibmpnn_matched/inputs/complex_fv_her2.pdb" % TASK, "sha256": "4e774d2a59edbe1e9dbfcf88e15a0a483b7021d46b1a31f5cf171e09cbfc5ac9"},
    "antibody_fv.pdb": {"sha256": "1866856a37221fc8dc59f29d7f075714acde9d1fe1523e5038077f4c249b492c"},
    "antigen_her2.pdb": {"sha256": "66863dac0dbd4f6e6d9739eeacc5abfd5baab736ddd52df8b99f319c706cbe92"},
    "reference_sequences.json": {"sha256": "7a32d7d9db34a9a2f1bb3f873096eb9327af27359469de01729321524da880ba"},
    "crystal_contacts.csv": {"sha256": "75d3f880bc3592df62eb89ae79c89da2fe9e3c70f1164234281f005773e24bcd"}
  },
  "workflow_plan": {
    "designed": 3, "selected": 1,
    "stages": [
      {"id": "S1", "purpose": "AntiBMPNN CDR redesign on fixed complex backbone", "depends": [], "tool": "AntiBMPNN"},
      {"id": "S2", "purpose": "edit-mask verification + dedupe", "depends": ["S1"], "tool": "local python"},
      {"id": "S3", "purpose": "matched Boltz2 complex predictions (ref + candidates)", "depends": ["S2"], "tool": "Boltz2"},
      {"id": "S4", "purpose": "interface analysis + Prodigy + properties", "depends": ["S3"], "tool": "local python + Prodigy + Antibody_Prediction"},
      {"id": "S5", "purpose": "benchmark comparison + bundle", "depends": ["S4"], "tool": "local python"}
    ]
  },
  "stages": [],
  "artifact_links": {"workflow_md": "src/%s/run_001_antibmpnn_matched/workflow.md" % TASK, "logs": "src/%s/run_001_antibmpnn_matched/logs/" % TASK},
  "completion_summary": {"last_update": "2026-11-14T11:09:09Z", "note": "stage 0 complete; S1 next"}
}
with open(os.path.join(ENV, "configs", TASK, "run_001_antibmpnn_matched.json"), "w") as f:
    json.dump(cfg1, f, indent=2)

for rid, wid, status, reason in (
    ("run_002_agcdr_backbone", "wf_agcdr_diff_backbone", "not_selected",
     "backbone resampling departs from native pose; matched-conditions comparison would be confounded; inputs staged and feasible"),
    ("run_003_igdesign_inverse_fold", "wf_igdesign_inverse_fold", "not_run",
     "platform igdesign fixed zero-based CDR position sets on B/A/C chain layout not available/verifiable in this session; cannot validate payload against contract"),
):
    cfg = {
      "task_id": TASK, "run_id": rid, "workflow_id": wid, "status": status,
      "lineage": {"parent": None, "derived_from": "PDB 1N8Z", "historical_components": []},
      "task_requirements": {"objective": "as run_001", "constraints": ["as run_001"], "metrics": []},
      "input_inventory": {"shared staged inputs": "src/%s/run_001_antibmpnn_matched/inputs/ (read-only)" % TASK},
      "workflow_plan": {"designed": 3, "selected": 1, "non_execution_reason": reason},
      "stages": [],
      "artifact_links": {"workflow_md": "src/%s/%s/workflow.md" % (TASK, rid)},
      "completion_summary": {"last_update": "2026-11-14T11:09:09Z", "status": status, "reason": reason}
    }
    with open(os.path.join(ENV, "configs", TASK, rid + ".json"), "w") as f:
        json.dump(cfg, f, indent=2)

# run.yaml files
for rid in ("run_001_antibmpnn_matched", "run_002_agcdr_backbone", "run_003_igdesign_inverse_fold"):
    cfg_rel = "configs/%s/%s.json" % (TASK, rid)
    cfgp = os.path.join(ENV, cfg_rel)
    import hashlib
    h = hashlib.sha256(open(cfgp, "rb").read()).hexdigest()
    status = "in_progress" if rid == "run_001_antibmpnn_matched" else ("not_selected" if "002" in rid else "not_run")
    y = f"""run_id: {rid}
task_id: {TASK}
workflow_id: {'wf_antibmpnn_fixed_backbone_cdr' if rid=='run_001_antibmpnn_matched' else ('wf_agcdr_diff_backbone' if '002' in rid else 'wf_igdesign_inverse_fold')}
status: {status}
lineage:
  parent: null
  derived_from: PDB 1N8Z sha256 ed934d36503335c6764b08880f9e50933d99eb13b9bf145339cfcaee150eb21e
counts:
  designed_workflows: 3
  selected_workflows: 1
config:
  path: ../../../../{cfg_rel}
  sha256: {h}
last_update: 2026-11-14T11:09:09Z
"""
    with open(os.path.join(ENV, "src", TASK, rid, "run.yaml"), "w") as f:
        f.write(y)
    print("wrote", rid)

# log seeds
log1 = """# agent_scientist_log.md — run_001_antibmpnn_matched

- 2026-11-14T11:09:09Z Session start. Task md + benchmark md + monoclonal.md guide read. 3 workflows designed (run_001 selected, run_002 not_selected, run_003 not_run); configs + run.yaml written.
- 2026-11-14T11:10Z Stage 0 executed: 1N8Z downloaded (sha256 ed934d36...), chains verified A=trastuzumab light(214), B=heavy(220), C=HER2(581/607 modeled; gaps 102-110,303-305,361-364,581-590); VH/VL 100% identity to trastuzumab consensus; Fv+HER2 split PDBs prepared and hash-pinned. Biological assembly = as-deposited (identity BIOMT).
- Zenodo released control archive (4.1 GB) not retrievable within session budget -> comparison controls documented NEEDS_INPUT; published REF15 endpoints retained from benchmark md only.
"""
os.makedirs(os.path.join(ENV, "src", TASK, "run_001_antibmpnn_matched", "logs"), exist_ok=True)
with open(os.path.join(ENV, "src", TASK, "run_001_antibmpnn_matched", "logs", "agent_scientist_log.md"), "w") as f:
    f.write(log1)
with open(os.path.join(ENV, "src", TASK, "run_001_antibmpnn_matched", "logs", "execution_summary.md"), "w") as f:
    f.write("# execution_summary.md — run_001_antibmpnn_matched\n\nStage 0 (input verification) complete. Design/evaluation stages pending.\n")
print("logs seeded")
