import os, glob
RES_REQ = ['report.md','candidates.csv','shortlist.csv','sequences.fasta','metrics.csv','benchmark_comparison.csv']
SRC_REQ = ['workflow.md','run.yaml','logs/agent_scientist_log.md','logs/execution_summary.md']
rows=[]
for tdir in sorted(glob.glob('results/task_*')):
    t=os.path.basename(tdir)
    for rdir in sorted(glob.glob(f'{tdir}/*/')+[f'{tdir}/'+''.join(x) for x in []]):
        r=os.path.basename(rdir.rstrip('/'))
        if r==t: continue
        missing=[f for f in RES_REQ if not os.path.exists(rdir+f)]
        rows.append((t,r,'results',missing))
for tdir in sorted(glob.glob('src/task_*')):
    t=os.path.basename(tdir)
    for rdir in sorted(glob.glob(f'{tdir}/*/')):
        r=os.path.basename(rdir.rstrip('/'))
        if r==t: continue
        missing=[f for f in SRC_REQ if not os.path.exists(rdir+f)]
        rows.append((t,r,'src',missing))
from collections import defaultdict
agg=defaultdict(lambda: {'results':{}, 'src':{}})
for t,r,k,m in rows: agg[t][k][r]=m
for t in sorted(agg):
    print(t)
    allruns=sorted(set(agg[t]['results'])|set(agg[t]['src']))
    for r in allruns:
        mr=agg[t]['results'].get(r,'NO-DIR')
        ms=agg[t]['src'].get(r,'NO-DIR')
        def fmt(m): return 'complete' if m==[] else ('missing: '+','.join(m) if m else m)
        print(f"  {r}: results[{fmt(mr)}] src[{fmt(ms)}]")
