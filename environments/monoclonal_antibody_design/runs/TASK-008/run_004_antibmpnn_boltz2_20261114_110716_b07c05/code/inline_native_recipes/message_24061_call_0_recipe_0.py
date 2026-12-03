import json
from pathlib import Path
W=Path('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_008_egfr_scfv_design/run_002/inputs/execution_records/raw/epitope_local_v1')
AA3={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
def parse(p):
    ch={}
    for l in open(p):
        if l.startswith('ATOM'):
            c=l[21]; n=int(l[22:26])
            r=ch.setdefault(c,{}).setdefault(n,{'aa':AA3.get(l[17:20].strip(),'X'),'atoms':[]})
            xyz=(float(l[30:38]),float(l[38:46]),float(l[46:54])); r['atoms'].append(xyz)
            if l[12:16].strip()=='CA': r['CA']=xyz
    return ch
inp=parse(W/'output'/'input_complex.pdb')
print('input complex chains:', {c:len(inp[c]) for c in sorted(inp)})
for s in sorted((W/'output').glob('*sample*.pdb')):
    ch=parse(s)
    print(f'-- {s.name.split("_platform_")[1]}: chains', {c:len(ch[c]) for c in sorted(ch)})
    if s.name.endswith('sample000_seed2026.pdb'):
        # missing residue ranges per chain vs input
        for c in ('H','L','A'):
            miss=[n for n in sorted(inp[c]) if n not in ch.get(c,{})]
            # compress to ranges
            rng=[]; 
            for n in miss:
                if rng and n==rng[-1][1]+1: rng[-1][1]=n
                else: rng.append([n,n])
            print(f'   {c} missing vs input: {len(miss)} residues', rng[:8])
        # where are out-of-range CA bonds in H?
        import math
        nums=sorted(n for n in ch['H'] if 'CA' in ch['H'][n])
        bad=[(nums[i],nums[i+1],round(math.dist(ch['H'][nums[i]]['CA'],ch['H'][nums[i+1]]['CA']),1)) for i in range(len(nums)-1) if not 2.5<=math.dist(ch['H'][nums[i]]['CA'],ch['H'][nums[i+1]]['CA'])<=5.0]
        print('   H out-of-range CA bonds (i->j, A):', bad)
        numsA=sorted(n for n in ch['A'] if 'CA' in ch['A'][n])
        badA=[(numsA[i],numsA[i+1],round(math.dist(ch['A'][numsA[i]]['CA'],ch['A'][numsA[i+1]]['CA']),1)) for i in range(len(numsA)-1) if not 2.5<=math.dist(ch['A'][numsA[i]]['CA'],ch['A'][numsA[i+1]]['CA'])<=5.0]
        print('   A out-of-range CA bonds (i->j, A):', badA[:6], '... total', len(badA))
# sample 3 gates summary from saved validation
rep=json.load(open(W/'original_gates_validation.json'))
for e in rep['samples']:
    print(e['sample'].split('_platform_')[1], '| fw_rmsd H/L:', e.get('H_framework_ca_rmsd_A'), e.get('L_framework_ca_rmsd_A'),
          '| clash:', e.get('min_cdr_antigen_dist_A'), '| pass:', e['sample_gate_pass'])
print('ALL_ORIGINAL_GATES_PASS:', rep['ALL_ORIGINAL_GATES_PASS'])
