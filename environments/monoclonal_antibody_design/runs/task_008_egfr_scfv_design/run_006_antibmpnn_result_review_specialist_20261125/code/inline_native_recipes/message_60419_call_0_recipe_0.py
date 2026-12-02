from sci_tools import terminal
# Look for README / example plan files in the execution_runtime and task7
base='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime'
out=terminal(f'find {base} -maxdepth 2 -type f | sort')
print(out['output'][:3000])
# task7 .execution example plan/return files
t7='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/.execution'
out2=terminal(f'find {t7} -maxdepth 2 -type f | sort')
print("=== task7 .execution ===")
print(out2['output'][:3000])
