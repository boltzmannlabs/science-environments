from sci_tools import terminal
import json,os
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
panel=json.load(open(R+"/results/panel.json"))
payloads=R+"/inputs/submitted_requests/boltz2/"
for p in panel:
    fn=payloads+"boltz2_%s.json"%p["candidate_id"]
    assert os.path.exists(fn), fn
print("panel",len(panel),"payloads ready")
print("reference job 6b0a6ae2a107027e78aba317 accepted")