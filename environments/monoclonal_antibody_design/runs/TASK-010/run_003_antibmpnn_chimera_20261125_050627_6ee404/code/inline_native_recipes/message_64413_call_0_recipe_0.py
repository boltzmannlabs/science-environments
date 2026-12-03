from sci_tools import terminal
import json
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
NR=f"{ROOT}/single_target_4g6j_20261126T072534Z"
H=f"{NR}/research_handoffs"
# Dump findings that carry execution parameters
for fn in ["antigen_research.json","scout_generation_tools.json","benchmark_protocol.json","workflow_options.json","scout_evaluation_tools.json","evidence_review_preflight.json"]:
    d=json.load(open(f"{H}/{fn}"))
    print("="*30,fn)
    for f in d.get("findings",[]):
        fid=f.get("finding_id","")
        claim=str(f.get("claim",""))
        if any(k in fid for k in ["antigen.1","antigen.2","antigen.3","scout.gen.003","scout.gen.004","scout.gen.005","scout.eval.001","bench.10","wf.2","wf.3","wf.6","wf.7","wf.8","review.1","review.6"]):
            print(f"  {fid}: {claim[:300]}")
            ev=f.get("evidence",f.get("basis",""))
            if isinstance(ev,dict): print("     evidence:",str(ev)[:300])
