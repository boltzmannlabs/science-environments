import json, hashlib, datetime
from pathlib import Path
ROOT=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design")
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
cp={
 "updated_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
 "session_id":"20261125_050429_60bcad",
 "task_id":"task_007_huj3_gp120_fixed_framework_design",
 "status":"COMPLETE",
 "ledger_check_complete":{"complete":True,"plan_sha256":"ed50eac3bb637148c1f23841ed2ff0c2ad66e74ba36757298830c2d67be42d6a","results_sha256":"d4737b1b318310a992feca99b3a076fbb64fa522b386d2c23432c1b38101f984","reasons":[]},
 "stages":{s:"completed" for s in ["S1_prepare","S2_generate","S3_validity","S4_properties","S5_selection","S6_report"]},
 "final_review":{"verdict":"accept_with_notes","worker":"monoclonal-evidence-reviewer-v2","leaf_native_run_id":"sa-0-058e64cd","phase":"result_review","unresolved_required":[],
   "chain":{"antibody-specialist-v2":"sa-0-3c28845c","monoclonal-research-coordinator":"sa-0-cacc0cbc","monoclonal-evidence-reviewer-v2":"sa-0-058e64cd"},
   "documentation_addendum":"result_review/documentation_addendum.md closes reviewer notes N1 (coefficient table recorded) and N2 (tiebreak implementation detail; no reported result changed)."},
 "verified_artifacts":{f.name:sha(f) for f in sorted((ROOT/"08_results/huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design").iterdir()) if f.is_file()},
 "science_summary":{"unique_valid_candidates":{"G1":4,"G2":14,"G3":22},"property_csv_rows":164,"shortlist_rows":14,
   "endpoints":"PD1/PD2/PD3 via peptides 0.5.0 over S1/S2/S3/S4, pH 7.4 Lehninger termini charged, parent-matched deltas",
   "benchmark":"Fig2c juxtaposition only; no replication/improvement claim"},
 "do_not_repeat":"All generation, validity, property, selection, packaging and independent review work is complete and frozen. Do not regenerate sequences or rerun accepted jobs. A continuation should reconcile check-complete=true and stop; no new scientific work is authorized.",
 "limitations":["Low diversity is a direct result of predeclared temp-0.1 sampling; reported, not filtered.","Structural re-scoring of new candidates not performed (not one of the three requested properties).","Ledger initialized late in a resumed session; research returns and all computations preserved with real hashes."]
}
p=ROOT/"STATE.md"
p.write_text(json.dumps(cp,indent=1)+"\n")
print("STATE.md written:",p)
print("check-complete still true:")
