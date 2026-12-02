import json
ag=None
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
for k in ['cand_002','cand_034','cand_038','cand_050','cand_061']:
    tasks.append({"name":k,"sequences":[{"proteinChain":{"count":1,"sequence":recs[k]}},{"proteinChain":{"count":1,"sequence":ag}}]})
tasks.append({"name":"parent_control","sequences":[{"proteinChain":{"count":1,"sequence":parent}},{"proteinChain":{"count":1,"sequence":ag}}]})
json.dump(tasks, open('w3_protenix/inputs/w3_tasks.json','w'), indent=1)
print('6 tasks written; sequences 242+115 aa each')
