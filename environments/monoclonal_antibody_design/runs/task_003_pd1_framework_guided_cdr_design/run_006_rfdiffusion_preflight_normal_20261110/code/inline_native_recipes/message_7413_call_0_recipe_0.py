three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
path='/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_003_pd1_framework_guided_cdr_design/evidence/reference/task003_h965_pd1.pdb'
res={}; order=[]
with open(path) as f:
    for line in f:
        if line.startswith('ATOM'):
            ch=line[21]
            if ch not in res: res[ch]={}; order.append(ch)
            rn=line[17:20].strip(); ss=int(line[22:26].strip())
            res[ch][ss]=three2one.get(rn,'X')
for ch in order:
    r=res[ch]; seq=''.join(r[k] for k in sorted(r))
    print(f"chain {ch}: {min(r)}-{max(r)} len={len(r)}"); print(seq); print()
