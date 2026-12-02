three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
import json
nat = json.loads(open('/home/boltzmann10/lcat_task004/run_5bv7_abflow/reference/native_5bv7.json').read())
nH, nL = nat['heavy_chain_seq'], nat['light_chain_seq']
def seq(f, ch):
    s = ''
    for line in open(f):
        if line.startswith('ATOM') and line[21]==ch and line[12:16].strip()=='CA':
            s += three2one.get(line[17:20].strip(),'X')
    return s
# Check ALL 32 candidates for framework preservation pattern
import glob
h3s = set()
issues = 0
for f in sorted(glob.glob('gen_diffab_n32/5bv7_diffab_*.pdb')):
    dH = seq(f,'C')
    if not (dH[:95]==nH[:95] and dH[114:]==nH[114:126] and len(dH)==125):
        issues += 1
    h3s.add(dH[95:114])
print('framework issues:', issues, '/ 32')
print('unique H3s:', len(h3s))
print('sample H3s:', list(h3s)[:4])
native_h3 = nH[95:114]
best = max(h3s, key=lambda s: sum(a==b for a,b in zip(s,native_h3)))
print('closest to native:', best, sum(a==b for a,b in zip(best,native_h3)),'/19')
# light chain: where does dL differ from nL?
dL = seq('gen_diffab_n32/5bv7_diffab_000.pdb','B')
# find longest common prefix/suffix
i = 0
while i < min(len(dL),len(nL)) and dL[i]==nL[i]: i+=1
j = 0
while j < min(len(dL),len(nL))-i and dL[-1-j]==nL[-1-j]: j+=1
print('L common prefix:', i, 'suffix:', j, '| nL mid:', nL[i:len(nL)-j], '| dL mid:', dL[i:len(dL)-j])
