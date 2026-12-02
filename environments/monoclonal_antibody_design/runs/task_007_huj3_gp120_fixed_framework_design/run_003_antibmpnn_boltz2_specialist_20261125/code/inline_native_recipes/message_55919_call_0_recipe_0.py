import hashlib, json
from pathlib import Path
ROOT=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design")
RES=ROOT/"08_results/huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design"
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
man={"task_id":"task_007_huj3_gp120_fixed_framework_design","run_id":"run_001_huj3_cdr_fixed_framework_design",
 "task_root":str(ROOT),"bundle_dir":str(RES),
 "plan_sha256":"ed50eac3bb637148c1f23841ed2ff0c2ad66e74ba36757298830c2d67be42d6a",
 "results_sha256":"d4737b1b318310a992feca99b3a076fbb64fa522b386d2c23432c1b38101f984",
 "files":{f.name:{"sha256":sha(f),"bytes":f.stat().st_size} for f in sorted(RES.iterdir()) if f.is_file()},
 "support":{
   "validity_report":{"path":"run_001_huj3_cdr_fixed_framework_design/03_validity/validity_report.json","sha256":sha(ROOT/"run_001_huj3_cdr_fixed_framework_design/03_validity/validity_report.json")},
   "raw_pd":{"path":"run_001_huj3_cdr_fixed_framework_design/04_properties/raw/raw_pd.json","sha256":sha(ROOT/"run_001_huj3_cdr_fixed_framework_design/04_properties/raw/raw_pd.json")},
   "predeclaration":{"path":"run_001_huj3_cdr_fixed_framework_design/01_preparation/predeclaration.json","sha256":sha(ROOT/"run_001_huj3_cdr_fixed_framework_design/01_preparation/predeclaration.json")},
   "freeze_gate":{"path":"run_001_huj3_cdr_fixed_framework_design/01_preparation/freeze_gate.json","sha256":sha(ROOT/"run_001_huj3_cdr_fixed_framework_design/01_preparation/freeze_gate.json")},
 },
 "review_scope":"Audit completed task artifacts against the original task and frozen endpoint definitions: validity (121 aa, in-mask-only, 98-100 STY protected, framework identity), three descriptors PD1/PD2/PD3 with pH 7.4 Lehninger termini charged, scope separation S1/S2/S3/S4, parent-matched deltas, predeclared selection rule, Fig2c juxtaposition labelling, no cross-endpoint substitution. Independent reviewer must read actual files.",
 "known_limitations":["Low diversity (G1=4,G2=14,G3=22 unique of 1000) is a consequence of predeclared temp-0.1 sampling; reported not filtered.","Fig2c published values are same-quantity juxtaposition only, different sequences; no replication claim.","Structural re-scoring of new candidates not part of the three requested properties; not performed.","Ledger initialized late in resumed session; research returns and all computations preserved with real hashes."]
}
p=ROOT/"review_manifest.json"
p.write_text(json.dumps(man,indent=1)+"\n")
print(p, sha(p))
print(json.dumps(man["files"],indent=1))
