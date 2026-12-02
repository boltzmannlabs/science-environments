# and in 5GGS: A1 CA and Z63 CA distance
import math
tgt = {}
for line in open('/home/boltzmann10/.sci/cache/scratch/task003_paper/5ggs.pdb'):
    if line.startswith('ATOM') and line[12:16].strip()=='CA':
        key=(line[21], int(line[22:26]))
        if key in [('A',1),('A',100),('Z',63),('C',1)]:
            tgt[key]=(float(line[30:38]),float(line[38:46]),float(line[46:54]))
print(tgt)
if ('A',1) in tgt and ('Z',63) in tgt:
    print('A1-Z63 dist:', round(math.dist(tgt[('A',1)], tgt[('Z',63)]),2))
