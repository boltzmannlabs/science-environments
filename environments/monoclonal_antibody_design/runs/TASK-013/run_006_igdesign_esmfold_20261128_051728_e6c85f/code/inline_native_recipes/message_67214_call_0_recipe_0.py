from sci_tools import terminal, write_file
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
# extract reference VH/VL sequences from PDB using proven helper
H="/home/boltzmann10/.sci/skills/fixed-framework-cdr-design/scripts/extract_antibody_vhvl_from_pdb.py"
print(terminal(f"/home/boltzmann10/anaconda3/bin/python {H} {RUN}/inputs/5i5k_HLB.pdb --heavy H --light L -o {RUN}/analysis/reference_vhvl.json 2>&1 | sed -n '1,40p'; echo '---'; cat {RUN}/analysis/reference_vhvl.json 2>/dev/null | head -30")["output"])
