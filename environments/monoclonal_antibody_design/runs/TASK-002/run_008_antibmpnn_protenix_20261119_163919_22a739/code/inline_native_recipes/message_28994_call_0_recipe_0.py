# Build Protenix W3 input JSONs: 5 eligible W1 candidates + parent control, same construct as W1 (scFv single chain + PD-L1)
import json, os
os.makedirs('w3_protenix/inputs', exist_ok=True)
# antigen chain A sequence from study target (verify against cand_038 model)
three={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
seq={}
for line in open('research/sources/germinal_pdl1_target.pdb'):
    if line.startswith('ATOM') and line[21]=='A' and line[12:16].strip()=='CA':
        seq[int(line[22:26])]=three[line[17:20].strip()]
ag=''.join(seq[i] for i in sorted(seq))
assert len(ag)==115 and ag[36]=='I' and ag[39]=='W' and ag[97]=='M', 'epitope anchor mismatch'
print('PD-L1 chain A:', len(ag), 'epitope anchors I37/W40/M98 verified')

# parent scFv = W1 framework (from boltz2 input used for screening)
recs={}
name=None
for line in open('pdl1_results/designed_sequences.fasta'):
    if line.startswith('>'): name=line[1:].split()[0]
    else: recs[name]=recs.get(name,'')+line.strip()
parent=None
for k in recs:
    if 'parent' in k.lower(): parent=recs[k]
print('fasta records:', len(recs), '| parent present:', parent is not None, '| parent len:', len(parent) if parent else None)
targets=[k for k in recs if any(c in k for c in ['cand_002','cand_034','cand_038','cand_050','cand_061'])]
targets=sorted(targets)
print('W3 targets:', targets)
tasks=[]
for k in targets+[ [p for p in recs if 'parent' in p.lower()][0] ]:
    s=recs[k]
    assert len(s)==242, (k,len(s))
    tasks.append({"name":k.replace('|','_').replace(' ','_'),
      "sequences":[{"proteinChain":{"count":1,"sequence":s}},
                   {"proteinChain":{"count":1,"sequence":ag}}]})
json.dump(tasks, open('w3_protenix/inputs/w3_tasks.json','w'), indent=1)
print('tasks:',len(tasks),'-> w3_protenix/inputs/w3_tasks.json')
json.dump({"model":"protenix-v2 (local APRIL checkpoint reuse)","gpu_safeguards":"single process, bf16, use_msa=False (no server dependency), 1 seed 1 sample per task","construct":"scFv single chain (VH-linker-VL 242aa) + PD-L1 115aa, identical to W1 Boltz2 protocol","tasks":[t['name'] for t in tasks]}, open('w3_protenix/w3_run_manifest.json','w'), indent=1)
