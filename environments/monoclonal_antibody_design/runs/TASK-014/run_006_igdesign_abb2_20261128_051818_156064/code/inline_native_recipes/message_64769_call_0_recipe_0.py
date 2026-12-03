from sci_tools import terminal, read_file, search_files
D="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime"
print(terminal("find %s -type f -printf '%%p %%s\\n' | sort | head -60"%D)["output"])
for f in ["README.md"]:
    p=D+"/"+f
    try: print(read_file(p)["content"][:20000])
    except Exception as e: print(e)
B="/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_014_fxi_igdesign_cdr_redesign/code"
for f in ["run_igdesign.py","mem_efficient_loader.py","build_bundle.py","compute_aar.py","write_comparison_report.py"]:
    print("\n=====",f)
    print(read_file(B+"/"+f)["content"][:9000])