from sci_tools import terminal
root="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design"
PY="/home/boltzmann10/anaconda3/bin/python"
LDG="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
terminal("/home/boltzmann10/anaconda3/bin/python /home/boltzmann10/.sci/cache/scratch/mkev_t6.py",timeout=60)
for sid in ["S_candidate_validity","S_aggregation","S_humanness","S_interface_specificity","S_bundle"]:
    i = {"S_candidate_validity":1,"S_aggregation":2,"S_humanness":3,"S_interface_specificity":4,"S_bundle":5}[sid]
    out = terminal(f'{PY} {LDG} --root {root} validate --stage {sid} --evidence {root}/.execution/evidence_s{i}.json', timeout=120)
    print(sid, out["output"][:400])
