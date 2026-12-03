import json,hashlib,os
p="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/execution/frozen_plan.json"
R=os.path.dirname(os.path.dirname(p))
SRC="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone/inputs/"
d=json.load(open(p))
prep=next(s for s in d["stages"] if s["id"]=="PREP")
# prep declares verification.json and make_configs.py; add prepared inputs as declared outputs
for f in ["6hhc_seqres.pdb","fv_osocimab.pdb"]:
    prep["outputs"].append({"path":"inputs/"+f})
# QC needs PREP dep
qc=next(s for s in d["stages"] if s["id"]=="QC")
if "PREP" not in qc["depends_on"]: qc["depends_on"].insert(0,"PREP")
json.dump(d,open(p,"w"),indent=1)
from sci_tools import terminal
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
o=terminal("python3 %s --root %s import-plan --file %s"%(L,R,p))
print("rc",o["exit_code"],o["output"][:4000],o.get("stderr","")[:1500])