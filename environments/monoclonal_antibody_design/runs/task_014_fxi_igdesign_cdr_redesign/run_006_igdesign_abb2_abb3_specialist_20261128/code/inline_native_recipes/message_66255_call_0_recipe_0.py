from sci_tools import read_file
p="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_014_fxi_igdesign_cdr_redesign/run_002_igdesign_native_reconstruction/inputs/submitted_requests/boltz2_t014_reference_osocimab.json"
print(read_file(p)["content"][:4000])