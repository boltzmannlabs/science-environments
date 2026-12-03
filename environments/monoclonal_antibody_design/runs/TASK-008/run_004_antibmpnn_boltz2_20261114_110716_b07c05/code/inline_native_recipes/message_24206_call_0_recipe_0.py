import json, math
from pathlib import Path
W=Path('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_008_egfr_scfv_design/run_002/inputs/execution_records/raw/epitope_local_v2')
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
CDR={'H':[(26,33),(51,57),(96,108)],'L':[(27,32),(50,52),(89,97)]}
def in_cdr(c,n): return any(lo<=n<=hi for lo,hi in CDR.get(c,[]))
out={'note':'v2 complete-conditioning outputs; true peptide bonds only (j==i+1). H/L complete (no format omissions); A gaps = epitope-window antigen selection (expected junctions excluded by i+1 rule).','samples':{}}
allpass=True
for s in sorted((W/'output').glob('*sample*.pdb')):
    ch=parse(s); stats={}
    for c in ('H','L'):  # A: selected-window antigen, junctions expected
        nums=sorted(n for n in ch[c] if 'CA' in ch[c][n])
        bonds=[(i,math.dist(ch[c][i]['CA'],ch[c][i+1]['CA'])) for i in nums if (i+1) in ch[c] and 'CA' in ch[c][i+1]]
        bad=[(i,round(d,2)) for i,d in bonds if not 2.5<=d<=5.0]
        bad_cdr=[x for x in bad if in_cdr(c,x[0]) or in_cdr(c,x[0]+1)]
        bad_fw=[x for x in bad if x not in bad_cdr]
        stats[c]={'true_bonds':len(bonds),'bad':len(bad),'bad_in_cdr':len(bad_cdr),'bad_outside_cdr':len(bad_fw),
                  'worst':sorted(bad,key=lambda x:-x[1])[:6],'outside_worst':sorted(bad_fw,key=lambda x:-x[1])[:6]}
    gate=all(v['bad']==0 for v in stats.values())
    allpass&=gate
    out['samples'][s.name]={'connectivity':stats,'connectivity_gate_pass':gate}
out['ALL_TRUE_BOND_GATES_PASS']=allpass
json.dump(out,open(W/'corrected_connectivity_validation_v2.json','w'),indent=2)
for name,e in out['samples'].items():
    print(name.split('_v2_')[1][:11], 'pass:', e['connectivity_gate_pass'])
    for c,v in e['connectivity'].items():
        print(f"  {c}: bonds={v['true_bonds']} bad={v['bad']} (in-CDR {v['bad_in_cdr']}, OUTSIDE {v['bad_outside_cdr']})")
        print(f"      worst: {v['worst'][:4]}")
        if v['outside_worst']: print(f"      OUTSIDE-CDR worst: {v['outside_worst'][:4]}")
print('ALL PASS:',allpass)
