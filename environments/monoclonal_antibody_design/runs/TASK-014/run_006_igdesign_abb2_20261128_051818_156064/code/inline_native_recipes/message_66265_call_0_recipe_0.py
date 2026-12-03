from sci_tools import read_file, terminal
B="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign/run_002_igdesign_native_reconstruction/raw/"
print(read_file(B+"hcdr3_1shot_samples.csv")["content"][:2500])
print("---best100 head---")
print(read_file(B+"hcdr3_best100_samples.csv")["content"][:1400])
print("=== seqres pdb head ===")
print(read_file("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_014_fxi_igdesign_cdr_redesign/run_002_igdesign_native_reconstruction/inputs/6hhc_seqres.pdb")["content"][:1800])
print("=== prior AntiBMPNN results head ===")
print(read_file("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone/raw/hcdr3_scope/antibmpnn_results.csv")["content"][:1200])