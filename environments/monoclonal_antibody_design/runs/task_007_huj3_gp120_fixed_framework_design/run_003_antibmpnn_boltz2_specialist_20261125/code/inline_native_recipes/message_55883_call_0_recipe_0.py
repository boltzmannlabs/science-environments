from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
LEDGER="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
EV=f"{ROOT}/execution_evidence"
for stage in ["S1_prepare","S2_generate","S3_validity","S4_properties","S5_selection","S6_report"]:
    r=terminal(f"python3 {LEDGER} --root {ROOT} validate --stage {stage} --evidence {EV}/{stage}_evidence.json")
    out=r["output"]
    print(f"{stage}: {out[:400]}")
