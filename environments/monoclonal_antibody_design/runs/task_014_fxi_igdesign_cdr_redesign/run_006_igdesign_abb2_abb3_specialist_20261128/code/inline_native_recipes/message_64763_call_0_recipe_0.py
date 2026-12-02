from sci_tools import read_file, terminal
B="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_014_fxi_igdesign_cdr_redesign/run_002_igdesign_native_reconstruction"
for f in ["code/make_configs.py","code/evaluate_aar.py","code/compute_scrmsd.py","inputs/execution_records/full_config.json","run.yaml","workflow.md"]:
    r=read_file(B+"/"+f)
    print("\n=====",f," lines:",r.get("total_lines"))
    print(r["content"][:12000])
print("=== full task14 pipeline from boltpro tree ===")
B2="/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_014_fxi_igdesign_cdr_redesign"
print(terminal("find %s -type f -printf '%%p %%s\\n' | sort | head -80"%B2)["output"])