def fasta_stats(p):
    seqs={}
    name=None
    for line in open(p):
        line=line.strip()
        if line.startswith('>'): name=line[1:]; seqs[name]=''
        elif name: seqs[name]+=line
    return seqs
s=fasta_stats('reference_scfv.fasta')
for k,v in s.items(): print(k, len(v), v[:30]+'...')
e=fasta_stats('egfr_construct.fasta')
for k,v in e.items(): print('EGFR:', k, len(v))
# count CA in pdbs
for p in ['antibody_hl.pdb','antigen_egfr.pdb','complex_hla.pdb']:
    chains={}
    for line in open(p):
        if line.startswith('ATOM') and line[12:16].strip()=='CA':
            ch=line[21]; chains[ch]=chains.get(ch,0)+1
    print(p, chains)
import json
print('epitope residues:', len(json.load(open('epitope_1yy9.json'))))
