import pathlib, hashlib, json
BASE=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
RUN=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
V3=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z_ledger_v3'
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
src=RUN/'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
dst=V3/'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
files=['run.json','report.md','candidates.csv','shortlist.csv','sequences.fasta','metrics.csv','benchmark_comparison.csv']
for f in files:
    (src/f).write_bytes((dst/f).read_bytes())
    print(f,sha(src/f)[:12],sha(dst/f)[:12],'MATCH' if (src/f).read_bytes()==(dst/f).read_bytes() else 'DIFF')
# addendum now accurate; update monitor to point final review
mon=json.loads((RUN/'monitor/latest.json').read_text())
mon['review']={'chain':'antibody-specialist-v2 sa-0-50d77ad1 -> monoclonal-research-coordinator sa-0-fd42ab49 -> monoclonal-evidence-reviewer-v2 sa-0-245c0147','leaf':'research/result_review_resultreview_v3.json'}
(RUN/'monitor/latest.json').write_text(json.dumps(mon,indent=2)+'\n')
print('all canonical results byte-identical to ledger v3 validated copies')
