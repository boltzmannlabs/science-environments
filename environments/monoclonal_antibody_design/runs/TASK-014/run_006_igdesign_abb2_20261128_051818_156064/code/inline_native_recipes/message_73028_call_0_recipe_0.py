from sci_tools import terminal,read_file
import os,glob
T15="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
print("=== ABB2 wrapper candidates ===")
print(terminal("find /home/boltzmann10/new_agent_scienece_env/antibody_design -path '*task_015*' -name 'run_abb2_lib.py' -printf '%p %s\\n' 2>/dev/null; find /home/boltzmann10 -maxdepth 6 -path '*task015*' -name 'run_abb2_lib.py' -printf '%p %s\\n' 2>/dev/null | head")["output"])
print("=== rl_structure env ===")
print(terminal("/home/boltzmann10/anaconda3/envs/rl_structure/bin/python -c 'import sys,torch; print(sys.version.split()[0], torch.__version__, torch.cuda.is_available())' 2>&1 | head -5")["output"])
print("=== prior ABB3 structures in original run ===")
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
print(terminal("ls %s/results/raw/abb3_structures/*.pdb | head; ls %s/results/raw/abb3_structures/*.pdb | wc -l"%(R,R))["output"])
print("=== ABB2 weights search bounded ===")
print(terminal("find /home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z -maxdepth 4 \\( -iname '*abb2*' -o -iname '*.ckpt' \\) -printf '%p %s\\n' 2>/dev/null | head -30")["output"])