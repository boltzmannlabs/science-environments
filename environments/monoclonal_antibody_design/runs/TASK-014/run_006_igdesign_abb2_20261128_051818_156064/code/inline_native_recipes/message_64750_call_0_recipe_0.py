from sci_tools import terminal, read_file
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
for sub in ["init","import-plan","import-return","validate","schedule","record-review","decide","record-job","block","amend-endpoint"]:
    o=terminal("python3 %s %s --help 2>&1 | head -60"%(L,sub))
    print("=====",sub,"=====\n",o["output"])
print("=== project root ===")
PR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign"
print(terminal("find %s -maxdepth 3 -type d -printf '%%p\\n' | sort"%PR)["output"])
print("=== prior src code files ===")
print(terminal("find /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_014_fxi_igdesign_cdr_redesign -type f -printf '%%p %%s\\n' | sort")["output"][:12000])