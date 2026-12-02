from sci_tools import terminal
LEDGER='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
PY='/home/boltzmann10/anaconda3/bin/python'
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design'
IMPS=ROOT+'/.execution/imports'
for w in ['antigen-researcher-v2','antibody-tool-scout-v2','antibody-workflow-scientist-v2','monoclonal-benchmark-analyst','monoclonal-evidence-reviewer-v2']:
    o=terminal(f'{PY} {LEDGER} --root {ROOT} import-return --file {IMPS}/{w}.json')
    print(w,'=>',o['output'].strip()[:400])
