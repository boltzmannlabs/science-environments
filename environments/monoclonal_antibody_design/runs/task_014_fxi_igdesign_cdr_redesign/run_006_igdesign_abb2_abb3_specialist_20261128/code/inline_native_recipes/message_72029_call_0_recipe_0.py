from sci_tools import read_file
import json
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
d=json.load(open(R+"/review/final_result_review.json"))
print(read_file(R+"/review/final_result_review.json")["content"][:6000])