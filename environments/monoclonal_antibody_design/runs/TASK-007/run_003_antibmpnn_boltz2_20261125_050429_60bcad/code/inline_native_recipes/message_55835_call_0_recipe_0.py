from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
LEDGER="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
TASK="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_007_huj3_gp120_fixed_framework_design.md"
# init with concrete required deliverables so completion can be verified
cmd=f"python3 {LEDGER} --root {ROOT} init --task-id task_007_huj3_gp120_fixed_framework_design --task-file {TASK} --required-output 08_results/huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/designed_sequences.fasta --required-output 08_results/huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/property_predictions.csv --required-output 08_results/huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/metrics.json --required-output 08_results/huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/shortlist.csv --required-output 08_results/huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/report.md"
r=terminal(cmd)
print("INIT:",r["output"][:1000])
cmd2=f"python3 {LEDGER} --root {ROOT} import-plan --file {ROOT}/execution_plan.json"
r2=terminal(cmd2)
print("PLAN:",r2["output"][:2000])
