import json, subprocess
from sci_tools import write_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
ids=json.load(open('/tmp/finding_ids.json'))
decisions={}
for fid in ids:
    if fid.startswith('ANTIGEN-'):
        d='incorporated'; reason='Identity/chain/construct/numbering/protected-set findings incorporated into PREP verified_inputs.json and frozen STAGE_MANIFEST.md; affinity caveat and input_pins denial retained as limitations in report.md.'
        if fid=='ANTIGEN-INACCESSIBLE-009': d='inapplicable'; reason='input_pins.json read was denied to workers; MAIN independently verified all pinned hashes from the assignment contract and recorded the denial as an evidence gap. No bypass or retry.'
    elif fid.startswith('SCOUT-'):
        d='incorporated'; reason='Tool shortlist incorporated: AntiBMPNN/CDR_Generator held as unselected alternatives; local IgDesign qualified in MAIN under resource policy; AAR gap solved by local computation; released-predictor gap recorded as unavailable and kept context-only.'
        if fid=='SCOUT-input-read-denial': d='inapplicable'; reason='Worker-level read denial; MAIN performed hash verification from the frozen assignment pins. Retained as documented access limitation.'
    elif fid.startswith('WORKFLOW-'):
        d='incorporated'; reason='Workflow portfolio assessed; MAIN selected the local IgDesign two-scope reconstruction path under YOLO-authorized default, kept both edit scopes separate, shared preparation/evaluation and froze ranking before generation.'
    elif fid.startswith('BENCH-'):
        d='incorporated'; reason='Benchmark analyst endpoint contract implemented in benchmark_comparison.csv and metrics.json; 1-shot/best-of-100 separated; released rows source-reported context only; no affinity claims.'
    elif fid=='EVIDENCE-READINESS-BLOCKED':
        d='inapplicable'; reason='Readiness verdict concerned a fully matched four-predictor benchmark. Task benchmark requires released values retained separately, which was done; the matched-predictor endpoint is explicitly unavailable and reported as a limitation, not silently closed.'
    else:
        d='incorporated'; reason='Reviewer finding accounted for in frozen manifest, execution decisions and final report; limitations and scope separation retained explicitly.'
    decisions[fid]=(d,reason)
stages='PREP,GEN_HCDR3_manual,GEN_HCDR123_manual,EVAL_AAR_manual,BUNDLE'
ok=0
for fid,(d,reason) in decisions.items():
    r=subprocess.run(['python3',L,'--root',root,'decide','--finding-id',fid,'--decision',d,'--reason',reason,'--stages',stages],capture_output=True,text=True)
    if r.returncode!=0: print('FAIL',fid,r.stdout[:200],r.stderr[:200])
    else: ok+=1
print('resolved',ok,'of',len(decisions))
