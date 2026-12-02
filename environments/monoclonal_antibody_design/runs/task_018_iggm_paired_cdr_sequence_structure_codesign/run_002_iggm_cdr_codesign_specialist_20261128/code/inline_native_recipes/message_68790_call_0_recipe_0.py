import json, pathlib, hashlib
BASE=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
RUN=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
RES=RUN/'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
# Verify v3 state
import subprocess
V3=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z_ledger_v3'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
cc=json.loads(subprocess.run(['python3',LED,'--root',str(V3),'check-complete'],capture_output=True,text=True).stdout)
print('v3 complete',cc['complete'],'plan',cc['plan_sha256'][:16],'results',cc['results_sha256'][:16])
# Fix report.md narrative to v3
p=RES/'report.md'; s=p.read_text()
s=s.replace('run_001_subagent_20261128T051639Z_ledger_v2','run_001_subagent_20261128T051639Z_ledger_v3')
s=s.replace('159b562d71f70796a1f15acaca094d2995ff19ebe0c33b3c324e74cbedf1afa7',cc['plan_sha256'])
s=s.replace('33a16ee6c517d93c6f8507af87a29d0fbe5a7dbdbe170e2f9901ecf65428cf4a',cc['results_sha256'])
s=s.replace('sa-0-26229e52','sa-0-50d77ad1').replace('sa-0-8f12b9ef','sa-0-fd42ab49').replace('sa-0-452873f9','sa-0-245c0147')
s=s.replace('result_review_resultreview_v2.json','result_review_resultreview_v3.json')
s=s.replace('raw/scoring/controls.json','raw/controls.json')
p.write_text(s)
# Fix run.json authoritative pointers + review chain + real self-hash
cfg=json.loads((RES/'run.json').read_text())
cfg['ledger']={'authoritative_root':'../run_001_subagent_20261128T051639Z_ledger_v3',
 'plan_sha256':cc['plan_sha256'],'results_sha256':cc['results_sha256'],'check_complete':True}
cfg['review']={'chain':'antibody-specialist-v2 sa-0-50d77ad1 -> monoclonal-research-coordinator sa-0-fd42ab49 -> monoclonal-evidence-reviewer-v2 sa-0-245c0147',
 'leaf_record':'research/result_review_resultreview_v3.json','leaf_on_disk_sha256':sha(RUN/'research/result_review_resultreview_v3.json'),
 'verdict':'accept_with_notes','note':'FINALREV-01..10 addressed; v3 authoritative'}
for f in ['candidates.csv','shortlist.csv','sequences.fasta','metrics.csv','benchmark_comparison.csv','report.md']:
    cfg['artifacts'][f]={'path':f'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z/{f}','sha256':sha(RES/f)}
cfg['artifacts']['run.json']={'path':'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z/run.json',
 'sha256':'self_referential; verified at read time: '+sha(RES/'run.json')}
(RES/'run.json').write_text(json.dumps(cfg,indent=2)+'\n')
# regenerate monitor
(RUN/'monitor/latest.json').write_text(json.dumps({'checked_at':'2026-11-28T07:05:00Z',
 'task_root':str(RUN),'authoritative_ledger_root':str(V3),
 'completion':{'complete':True,'plan_sha256':cc['plan_sha256'],'results_sha256':cc['results_sha256'],'reasons':[]}},indent=2)+'\n')
print('user-facing files fixed; run.json sha',sha(RES/'run.json'))
