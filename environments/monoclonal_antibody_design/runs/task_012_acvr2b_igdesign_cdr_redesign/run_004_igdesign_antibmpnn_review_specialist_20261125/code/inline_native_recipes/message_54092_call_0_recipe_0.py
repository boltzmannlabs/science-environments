from sci_tools import read_file
import json
base="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign"
files=[
 f"{base}/research/records/monoclonal-evidence-reviewer-v2_record.json",
 f"{base}/research/DISPATCH_INSTRUCTION_v2.md",
 f"{base}/research/MAIN_import_return.json",
 f"{base}/research/vehicle_receipt.json",
 f"{base}/research/handoff_receipt.json",
]
for p in files:
    try:
        c=read_file(p, limit=80)["content"]
        print("="*30, p.split('/')[-1], "="*30)
        print(c[:3500])
    except Exception as e:
        print("ERR",p,e)
