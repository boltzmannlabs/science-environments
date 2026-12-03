import re
for i in [1,2,3]:
    t = open(f'/home/boltzmann10/.sci/cache/scratch/task003_paper/moesm{i}.txt').read()
    for m in re.finditer('EVQLL|QVQLV|DIQMT', t):
        s=max(0,m.start()-200); print(f'-- moesm{i} @{m.start()}')
        print(t[s:m.start()+600].replace('\n',' | '))
        print()
        break
