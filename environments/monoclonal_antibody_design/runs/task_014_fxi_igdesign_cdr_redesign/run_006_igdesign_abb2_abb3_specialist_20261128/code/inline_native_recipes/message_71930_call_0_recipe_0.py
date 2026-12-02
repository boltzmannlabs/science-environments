from sci_tools import terminal,read_file
import json
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
p="/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/repair_20261128T134526Z/task14/aar-endpoint-scope-discrepancy.json"
print(read_file(p)["content"][:8000])
aar=json.load(open(R+"/results/aar_metrics.json"))
for k in ["hcdr3_1shot","hcdr3_best100","hcdr123_1shot","hcdr123_best100","antibmpnn_hcdr3","antibmpnn_hcdr123"]:
    d=aar[k]; print(k,"one",d.get("one_shot",{}).get("overall_aar"),"best",d.get("best_of_n",{}).get("overall_aar"),"b20",d.get("best_of_20_aar"))