from sci_tools import read_file, terminal
B="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_014_fxi_igdesign_cdr_redesign/"
print("=== run002 tool_details ===")
r=read_file(B+"run_002_igdesign_native_reconstruction/inputs/execution_records/tool_details.json")
print(r["content"][:9000])
print("=== run001 tool_details ===")
r=read_file(B+"run_001_antibmpnn_fixed_backbone/inputs/execution_records/tool_details.json")
print(r["content"][:9000])
print("=== boltz2 doc ids ===")
for x in ["run_001_antibmpnn_fixed_backbone","run_002_igdesign_native_reconstruction"]:
    print(x, read_file(B+x+"/inputs/execution_records/boltz2_doc_ids.json")["content"][:3000])