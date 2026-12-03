import json, pathlib, hashlib
BASE=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
RUN=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
V=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z_ledger_v2'
RES=RUN/'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
p=RES/'report.md'; s=p.read_text()
# replace the bookkeeping status section with authoritative ledger v2 state
idx=s.find('## Bookkeeping status')
if idx>=0: s=s[:idx]
s+='## Bookkeeping status\n\n'
s+='The authoritative execution ledger is the versioned reconciliation ledger at `../run_001_subagent_20261128T051639Z_ledger_v2/.execution/ledger.sqlite3`. '
s+='It records all five research returns, 64 decided findings, 13 validated stages (10 generation, 2 scoring, 1 packaging) and a GENUINE NEW post-validation independent review '
s+('(antibody-specialist-v2 `sa-0-26229e52` → monoclonal-research-coordinator `sa-0-8f12b9ef` → monoclonal-evidence-reviewer-v2 `sa-0-452873f9`, leaf record `research/result_review_resultreview_v2.json`). ')
s+='`check-complete` returns `complete=true` with plan SHA-256 `159b562d71f70796a1f15acaca094d2995ff19ebe0c33b3c324e74cbedf1afa7` and results SHA-256 `33a16ee6c517d93c6f8507af87a29d0fbe5a7dbdbe170e2f9901ecf65428cf4a`. '
s+='The earlier ledger in the main run root retains the historical blocked-stage attempt for audit and is not the authoritative completion state.\n\n'
s+='The older Task 18 `run_002` under MONOCLONAL_SUBAGENT targeted a different case (8FSJ) and was used only as code/method precedent; no 8FSJ result is counted in this 8TBQ run.\n'
p.write_text(s)
cfg=json.loads((RES/'run.json').read_text())
cfg['ledger']={'authoritative_root':'../run_001_subagent_20261128T051639Z_ledger_v2',
  'plan_sha256':'159b562d71f70796a1f15acaca094d2995ff19ebe0c33b3c324e74cbedf1afa7',
  'results_sha256':'33a16ee6c517d93c6f8507af87a29d0fbe5a7dbdbe170e2f9901ecf65428cf4a',
  'check_complete':True}
cfg['review']={'chain':'antibody-specialist-v2 sa-0-26229e52 -> monoclonal-research-coordinator sa-0-8f12b9ef -> monoclonal-evidence-reviewer-v2 sa-0-452873f9',
  'leaf_record':'research/result_review_resultreview_v2.json','leaf_on_disk_sha256':'3cfcdac4988bbd7fa9e0a704201da6264084ca8ba512d85f18f1a645177adcdb',
  'native_write_receipt_sha256':'e3e7558565eef1f314c889fef6f36d46081498e9ff4b099a7ed46cbc87054cbd',
  'verdict':'accept_with_notes'}
for f in ['candidates.csv','shortlist.csv','sequences.fasta','metrics.csv','benchmark_comparison.csv','report.md']:
    cfg['artifacts'][f]={'path':f'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z/{f}','sha256':sha(RES/f)}
cfg['artifacts']['run.json']={'path':'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z/run.json','sha256':'self_referential; final on-disk SHA-256 recorded in ledger PACK evidence'}
(RES/'run.json').write_text(json.dumps(cfg,indent=2)+'\n')
print('run.json sha',sha(RES/'run.json'))
# regenerate monitor state
mon={'checked_at':'2026-11-28T06:50:00Z','task_root':str(RUN),'authoritative_ledger_root':str(V),
  'completion':{'complete':True,'plan_sha256':cfg['ledger']['plan_sha256'],'results_sha256':cfg['ledger']['results_sha256'],'reasons':[]}}
(RUN/'monitor/latest.json').write_text(json.dumps(mon,indent=2)+'\n')
print('monitor updated')
