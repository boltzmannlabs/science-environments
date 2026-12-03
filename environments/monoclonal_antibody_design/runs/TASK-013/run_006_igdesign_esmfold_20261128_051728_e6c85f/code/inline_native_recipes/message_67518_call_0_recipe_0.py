from sci_tools import terminal
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
print(terminal(f"python3 -c \"import numpy,matplotlib; print('numpy',numpy.__version__,'mpl',matplotlib.__version__)\"; echo '--- prior metrics.csv head ---'; head -4 /home/boltzmann10/new_agent_scienece_env/antibody_design/results/task_013_c5_igdesign_cdr_redesign/run_002_igdesign_reconstruction/metrics.csv")["output"])
