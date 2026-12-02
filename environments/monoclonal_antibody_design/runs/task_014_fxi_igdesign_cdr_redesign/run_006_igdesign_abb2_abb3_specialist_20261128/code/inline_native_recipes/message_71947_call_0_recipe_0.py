from sci_tools import read_file
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
print(read_file(R+"/execution/evidence_BUNDLE_AUDIT_V2.json")["content"][:2500])