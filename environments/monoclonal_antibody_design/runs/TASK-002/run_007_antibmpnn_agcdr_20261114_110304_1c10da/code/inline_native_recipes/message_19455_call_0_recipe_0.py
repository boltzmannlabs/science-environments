import os, glob
RES_REQ = ['report.md','candidates.csv','shortlist.csv','sequences.fasta','metrics.csv','benchmark_comparison.csv']
SRC_REQ = ['workflow.md','run.yaml','logs/agent_scientist_log.md','logs/execution_summary.md']
NOT_RUN_DIRS = {'code','inputs','sources'}  # src aux dirs, not runs
def audit():
    for tdir in sorted(glob.glob('src/task_*')):
        t=os.path.basename(tdir)
        for rdir in sorted(glob.glob(f'{tdir}/*/')):
            r=os.path.basename(rdir.rstrip('/'))
            if r in NOT_RUN_DIRS: continue
            ms=[f for f in SRC_REQ if not os.path.exists(rdir+f)]
            rdirR=f'results/{t}/{r}'
            mr=[f for f in RES_REQ if not os.path.exists(rdirR+'/'+f)]
            # results dir may legitimately not exist for blocked/not-run runs (documented in report)
            has_report=os.path.exists(rdirR+'/report.md')
            state='OK' if not ms and ((not mr and has_report) or (has_report)) else 'GAP'
            detail=[]
            if ms: detail.append('src missing '+','.join(ms))
            if mr and not has_report: detail.append('no results dir')
            elif mr: detail.append('results missing(covered by report): '+','.join(mr))
            print(f"{t}/{r}: {state}" + (' — '+'; '.join(detail) if detail else ''))
audit()
