from sci_tools import write_file, terminal
import json
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
for name in ['antigen-researcher-v2','antibody-tool-scout-v2','monoclonal-benchmark-analyst','antibody-workflow-scientist-v2','monoclonal-evidence-reviewer-v2']:
    r=terminal(f'python3 {LED} --root {RUN} import-return --file {RUN}/research/{name}.json')
    print(name, r['exit_code'], r['output'][:300])
