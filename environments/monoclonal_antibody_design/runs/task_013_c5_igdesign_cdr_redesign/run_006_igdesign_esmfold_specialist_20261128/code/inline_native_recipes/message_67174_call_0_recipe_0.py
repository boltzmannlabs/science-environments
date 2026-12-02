from sci_tools import terminal
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
print(terminal(f"head -3 {RUN}/runs/pools/hcdr123_pool.csv; echo '---'; head -3 {RUN}/runs/pools/hcdr3_pool.csv; echo '--- prior AAR evaluator ---'; cat /home/boltzmann10/new_agent_scienece_env/antibody_design/src/task_013_c5_igdesign_cdr_redesign/run_001_antibmpnn_matched/code/evaluate_aar.py | sed -n '1,120p'")["output"])
