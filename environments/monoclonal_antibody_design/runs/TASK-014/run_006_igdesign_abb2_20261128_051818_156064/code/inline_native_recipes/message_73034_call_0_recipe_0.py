from sci_tools import read_file
T15="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
for f in ["src/code/run_abb2_lib.py","src/code/predict_abb2.py","alternatives_20261128T170632Z/research/ev_EVAL_ABB2.json"]:
    print("\n=====",f)
    print(read_file(T15+"/"+f)["content"][:6000])