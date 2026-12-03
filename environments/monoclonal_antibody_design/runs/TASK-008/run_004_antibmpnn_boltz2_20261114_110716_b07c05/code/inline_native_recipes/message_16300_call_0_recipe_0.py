import json, re
recs = json.load(open('/home/boltzmann10/.sci/cache/scratch/pb_egfr_records.json'))
ref = [r for r in recs if r['name']=='vast-bear-marble'][0]
seq = ref['sequence']
open('reference_scfv.fasta','w').write('>cetuximab_scFv_vast-bear-marble\n'+seq+'\n')
print('scFv len', len(seq))
# find linker
linker='GGGGSGGGGSGGGGS'
i = seq.find(linker)
print('linker at', i+1, '->', i+15)
vh, vl = seq[:i], seq[i+15:]
print('VH', len(vh)); print(vh)
print('VL', len(vl)); print(vl)
# 1YY9 chains
def chseq(ch):
    seen={}; 
    for l in open('1yy9.pdb'):
        if l.startswith('ATOM') and l[21]==ch:
            key=int(l[22:26]); seen[key]=l[17:20].strip()
    return seen
three2one={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
D=chseq('D'); C=chseq('C')
heavy=''.join(three2one[D[k]] for k in sorted(D))
light=''.join(three2one[C[k]] for k in sorted(C))
print('1YY9 heavy len', len(heavy)); print(heavy)
print('1YY9 light len', len(light)); print(light)
# identity: scFv VH vs 1YY9 heavy first len(vh)
h=heavy[:len(vh)]; l=light[:len(vl)]
ih=sum(a==b for a,b in zip(vh,h))/len(vh)
il=sum(a==b for a,b in zip(vl,l))/len(vl)
print(f'VH vs 1YY9-D[:{len(vh)}] identity {ih:.3f}')
print(f'VL vs 1YY9-C[:{len(vl)}] identity {il:.3f}')
json.dump({'vh':vh,'vl':vl,'linker':linker,'heavy_1yy9':heavy,'light_1yy9':light}, open('ref_vs_1yy9.json','w'))
