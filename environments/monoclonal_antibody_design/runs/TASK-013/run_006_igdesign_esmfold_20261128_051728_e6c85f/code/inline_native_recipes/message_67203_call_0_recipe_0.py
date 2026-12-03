from sci_tools import terminal
P="/home/boltzmann10/new_agent_scienece_env/antibody_design/src/task_013_c5_igdesign_cdr_redesign/run_001_antibmpnn_matched/code/scrmsd_analysis.py"
print(terminal(f"sed -n '1,180p' {P}")["output"])
