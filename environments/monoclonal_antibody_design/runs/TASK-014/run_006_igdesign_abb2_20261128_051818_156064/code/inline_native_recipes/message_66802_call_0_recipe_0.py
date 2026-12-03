from sci_tools import read_file
B="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone/code/"
for f in ["verify_mask.py","select_candidates.py","echo_and_scrmsd.py"]:
    print("=====",f)
    print(read_file(B+f)["content"][:11000])