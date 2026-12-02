import json, subprocess
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
Root = "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent"
stage_map = {  # map my decision stage labels -> frozen stage ids
 "p0-intake":"p0-intake","p0-numbering":"p0-intake","p0-controls":"p0-intake","p0-glycan":"p0-glycan","p0-conventions":"p0-intake","p0-toolcheck":"p0-intake",
 "ga-reuse-library":"ga-reuse-library","gb-generate":"ga-reuse-library",
 "e-s1-control":"e-s1-control","e-tc01-predict":"e-tc01-predict","e-tc02-chem":"e-tc02-chem","e-tc03-sasa":"e-tc03-sasa","e-tc04-md":"e-tc04-md",
 "e-tc05-prodigy":"e-tc05-prodigy","e-tc10-qc":"e-tc10-qc","e-seq-quality":"e-seq-quality","e-stabddg-optional":"e-stabddg-optional","e-benchmark-csv":"e-benchmark-csv","e-bundle":"e-benchmark-csv",
}
D = json.load(open(Root + "/execution/imports/decisions.json")) if False else None
# reuse the decision table built earlier (re-declared compactly)
exec(open(Root + "/execution/imports/decisions_src.py").read()) if False else None
print("placeholder")