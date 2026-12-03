import os, glob
RES_REQ = ['report.md','candidates.csv','shortlist.csv','sequences.fasta','metrics.csv','benchmark_comparison.csv']
SRC_REQ = ['workflow.md','run.yaml','logs/agent_scientist_log.md','logs/execution_summary.md']
NOT_RUN_DIRS = {'code','inputs','sources'}
gaps=0
for tdir in sorted(glob.glob('src/task_*')):
    t=os.path.basename(tdir)
    for rdir in sorted(glob.glob(f'{tdir}/*/')):
        r=os.path.basename(rdir.rstrip('/'))
        if r in NOT_RUN_DIRS: continue
        ms=[f for f in SRC_REQ if not os.path.exists(rdir+f)]
        has_report=os.path.exists(f'results/{t}/{r}/report.md')
        state = 'OK' if not ms and has_report else 'GAP'
        if state=='GAP': gaps+=1; print(f"{t}/{r}: GAP src-missing={ms} report={has_report}")
print('total gaps:', gaps, '— all runs compliant' if gaps==0 else '')
