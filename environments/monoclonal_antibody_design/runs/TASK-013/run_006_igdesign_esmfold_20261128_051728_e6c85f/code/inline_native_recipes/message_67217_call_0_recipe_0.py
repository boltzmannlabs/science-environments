from sci_tools import terminal
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
print(terminal(f"/home/boltzmann10/anaconda3/bin/python /home/boltzmann10/.sci/skills/fixed-framework-cdr-design/scripts/extract_antibody_vhvl_from_pdb.py {RUN}/inputs/5i5k_HLB.pdb 2>&1 | sed -n '1,60p'")["output"])
