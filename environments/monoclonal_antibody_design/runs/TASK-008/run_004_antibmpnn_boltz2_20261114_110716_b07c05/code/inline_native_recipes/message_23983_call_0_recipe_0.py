import json, math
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
CDR={'H':[(26,33),(51,57),(96,108)],'L':[(27,32),(50,52),(89,97)]}
def in_cdr(c,n): return any(lo<=n<=hi for lo,hi in CDR.get(c,[]))
out={'measurement_note':'CA-CA evaluated ONLY on true consecutive residue pairs (j==i+1, both present). Junctions across omitted residue ranges are output-format omissions (416-token budget), not geometry defects. HARD GATE: every true peptide bond 2.5-5.0 A.','samples':{}}
allpass=True
for s in sorted((W/'output').glob('*sample*.pdb')):
    ch=parse(s); stats={}
    for c in sorted(ch):
        nums=sorted(n for n in ch[c] if 'CA' in ch[c][n])
        bonds=[(i,math.dist(ch[c][i]['CA'],ch[c][i+1]['CA'])) for i in nums if (i+1) in ch[c] and 'CA' in ch[c][i+1]]
        bad=[(i,round(d,2)) for i,d in bonds if not 2.5<=d<=5.0]
        bad_cdr=[x for x in bad if in_cdr(c,x[0]) or in_cdr(c,x[0]+1)]
        bad_fw=[x for x in bad if x not in bad_cdr]
        stats[c]={'true_bonds':len(bonds),'bad_total':len(bad),'bad_in_cdr':len(bad_cdr),'bad_outside_cdr':len(bad_fw),
                  'worst':sorted(bad,key=lambda x:-x[1])[:5],'outside_cdr_worst':sorted(bad_fw,key=lambda x:-x[1])[:5]}
    gate=all(v['bad_total']==0 for v in stats.values())
    allpass&=gate
    out['samples'][s.name]={'connectivity':stats,'connectivity_gate_pass':gate}
out['ALL_TRUE_BOND_GATES_PASS']=allpass
json.dump(out,open(W/'corrected_connectivity_validation.json','w'),indent=2)
for name,e in out['samples'].items():
    print(name.split('_platform_')[1], 'pass:', e['connectivity_gate_pass'])
    for c,v in e['connectivity'].items():
        print(f"  {c}: true_bonds={v['true_bonds']} bad={v['bad_total']} (in-CDR {v['bad_in_cdr']}, outside {v['bad_outside_cdr']}) worst={v['worst'][:3]} outside_worst={v['outside_cdr_worst'][:3]}")
print('ALL PASS:', allpass)
