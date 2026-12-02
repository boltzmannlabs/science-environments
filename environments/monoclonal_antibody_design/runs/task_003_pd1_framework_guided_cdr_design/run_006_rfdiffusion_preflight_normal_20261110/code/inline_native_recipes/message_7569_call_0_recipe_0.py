import math
def ha(path, chain):
    out=[]
    with open(path) as f:
        for line in f:
            if line.startswith('ATOM') and line[21]==chain:
                try: out.append((int(line[22:26].strip()),)+tuple(map(float,line[30:54].split())))
                except: pass
    return out
# reference complex frame
ra=ha('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_003_pd1_framework_guided_cdr_design/evidence/reference/task003_h965_pd1.pdb','C')
# native 4ZQK frame
nb=ha('4ZQK.pdb','B')
def centroid(at): return tuple(sum(x[i] for x in at)/len(at) for i in (1,2,3))
def rmsd(a,b): return math.sqrt(sum((a[i]-b[i])**2 for i in range(3)))/len(a)
ca,cb=centroid(ra),centroid(nb)
print('ref C atoms',len(ra),'native B atoms',len(nb))
print('centroid dist',math.dist(ca,cb))
# superpose native onto ref (translation only for a first look)
print('RMSD after translation only:',rmsd([(x[1]-(cb[0]-ca[0]),x[2]-(cb[1]-ca[1]),x[3]-(cb[2]-ca[2])) for x in nb],[(x[1],x[2],x[3]) for x in ra]))
