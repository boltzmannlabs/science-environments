import os, glob
RES_REQ_REPORT='report.md'
gaps=0
for tdir in sorted(glob.glob('src/task_*')):
    t=os.path.basename(tdir)
    for rdir in sorted(glob.glob(f'{tdir}/*/')):
        r=os.path.basename(rdir.rstrip('/'))
        if r in {'code','inputs','sources'}: continue
        if not os.path.exists(f'results/{t}/{r}/{RES_REQ_REPORT}'):
            gaps+=1; print('GAP', t, r)
print('final gaps:', gaps)
