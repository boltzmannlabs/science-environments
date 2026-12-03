import json
three={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
s={}
for line in open('research/sources/germinal_pdl1_target.pdb'):
    if line.startswith('ATOM') and line[21]=='A' and line[12:16].strip()=='CA': s[int(line[22:26])]=three[line[17:20].strip()]
ag=''.join(s[i] for i in sorted(s))
recs={}; name=None
for line in open('pdl1_results/designed_sequences.fasta'):
    if line.startswith('>'): name=line[1:].split()[0]
    else: recs[name]=recs.get(name,'')+line.strip()
parent=open('w3_protenix/parent_scFv.txt').read().strip()
tasks=[]
for k in ['cand_002','cand_034','cand_038','cand_050','cand_061','parent_control']:
    full = parent if k=='parent_control' else recs[k]
    assert len(full)==242
    vh, vl = full[:120], full[135:]   # linker 121-135 omitted, W1 convention
    tasks.append({"name":k,"sequences":[
        {"proteinChain":{"count":1,"sequence":ag}},
        {"proteinChain":{"count":1,"sequence":vh}},
        {"proteinChain":{"count":1,"sequence":vl}}]})
json.dump(tasks, open('w3_protenix/inputs/w3_tasks_matched.json','w'), indent=1)
print('matched-construct tasks:',len(tasks),'(A=PD-L1 115, B=VH 120, C=VL 107; linker omitted = W1 Boltz2 convention)')
