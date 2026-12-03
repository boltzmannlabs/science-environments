from sci_tools import terminal
import hashlib, os, shutil, json
D="/home/boltzmann10/MONOCLONAL_SUBAGENT/task10_single_target_launch_20261126T072534Z"
T="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_010_chimera_epitope_conditioned_cdr_design.md"
B="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_010_chimera_epitope_conditioned_cdr_design/reference.md"
C="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_010_chimera_epitope_conditioned_cdr_design/case.json"
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
exp={"task.md":(f"{D}/task.md",T,"2cd87a2eb38897f04f6c2cfbaf63b2a5ac203d821fd5c675a465f3698502ff55"),
     "reference.md":(f"{D}/benchmark.md",B,"24ba0b64965cc1d16f85f9e96c1a7da8f6afbc0b50eb1974eada965aa817e929"),
     "case.json":(f"{D}/case.json",C,"319a04525d05e9590a01acc751b7794b12829b6c1b335aa809ba6658e0dfb57b")}
rec={"reconciliation":"restore pinned inputs from authoritative frozen launch-dir copies","at":"2026-11-26T07:55:00Z","files":[]}
for name,(src,dst,h) in exp.items():
    assert hashlib.sha256(open(src,'rb').read()).hexdigest()==h
    before=hashlib.sha256(open(dst,'rb').read()).hexdigest() if os.path.exists(dst) else None
    shutil.copyfile(src,dst)
    after=hashlib.sha256(open(dst,'rb').read()).hexdigest()
    rec["files"].append({"name":name,"before":before,"after":after,"expected":h,"restored":after==h})
    print(name,"restored:",after==h)
p=f"{NR}/work/pin_reconciliation.json";os.makedirs(os.path.dirname(p),exist_ok=True)
json.dump(rec,open(p,'w'),indent=2)
print("record:",p)
