from sci_tools import terminal
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
for st in ["A3_1","A123_1","A123_100"]:
    o=terminal("python3 %s --root %s invalidate --stage %s --reason 'OBSERVED_REVIEW_DEFECT: endpoint AAR value was recorded as the global best-of-100 HCDR3 maximum instead of the stage-specific source pool/rule. A3_1 must be hcdr3_1shot.one_shot=0.6923077; A123_1 must be hcdr123_1shot.one_shot=0.7241379; A123_100 must be hcdr123_best100.best_of_n=0.7931034. No raw science changes; evidence-only correction from results/aar_metrics.json.'"%(L,R,st))
    print(st,"rc",o["exit_code"],o["output"][:400])