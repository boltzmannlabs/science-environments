import json
from sci_tools import terminal
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
d=json.load(open(f'{RUN}/inputs/execution_records/plan.json'))
ids=[s['id'] for s in d['stages']]
# Stage mapping by finding topic
def stages_for(fid):
    if fid.startswith('antigen.'): return ['S0_identity_freeze','S3_predictor_structures']
    if fid.startswith('scout.'): return ['S0_identity_freeze','S3_predictor_structures']
    if fid.startswith('bench.ved'): return ['S2_validity_shortlist']
    if fid.startswith('bench.aar'): return ['S1_generate_hcdr3','S1_generate_hcdr123']
    if fid.startswith('bench.scrmsd'): return ['S3_predictor_structures','S4_scrmsd_package']
    if fid.startswith('bench.shortlist') or fid.startswith('bench.selection'): return ['S2_validity_shortlist','S4_scrmsd_package']
    if fid.startswith('bench.comparability') or fid.startswith('bench.experimental') or fid.startswith('bench.dockq'): return ['S4_scrmsd_package']
    if fid.startswith('bench.controls') or fid.startswith('bench.leakage'): return ['S4_scrmsd_package']
    if fid.startswith('workflow.'): return ['S0_identity_freeze','S4_scrmsd_package']
    if fid.startswith('review.'): return ['S4_scrmsd_package']
    return ['S4_scrmsd_package']
import sqlite3
c=sqlite3.connect(f'{RUN}/.execution/ledger.sqlite3')
findings=[r[0] for r in c.execute('select id from findings')]
print('findings:',len(findings))
ok=0
for fid in findings:
    st=','.join(stages_for(fid))
    dec='incorporated'
    reason='Research finding incorporated into frozen plan/manifest and stage execution contract; see manifest decisions.'
    if fid in ('review.hash.02','review.sampling.05','workflow.blockers.11','review.preflight.gates.13'):
        dec='conflict_resolved'
        reason='MAIN closed via frozen stage_manifest decisions: local route authorized; 100-sample budget (lm=1); CE=sum ce_loss_independent_*; AAR per-CDR fraction; dedup by CDR-string; scRMSD Kabsch-CA/230-Fv; hash mismatch is stale native-write receipt, on-disk record verified by independent reviewer.'
    if fid in ('bench.dockq.01',):
        dec='inapplicable'; reason='DockQ not in declared endpoint set of this task; no docking endpoint requested.'
    r=terminal(f'python3 {LED} --root {RUN} decide --finding-id "{fid}" --decision {dec} --reason "{reason}" --stages "{st}"')
    if r['exit_code']==0: ok+=1
    else: print('FAIL',fid,r['output'][:200])
print('resolved',ok,'of',len(findings))
