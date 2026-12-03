# Smoke test PASSED (7.7s/sample). Inspect the smoke output: did the CSP fold produce a complete H3 in the output?
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
AA3TO1={"ALA":"A","ARG":"R","ASN":"N","ASP":"D","CYS":"C","GLN":"Q","GLU":"E","GLY":"G","HIS":"H","ILE":"I","LEU":"L","LYS":"K","MET":"M","PHE":"F","PRO":"P","SER":"S","THR":"T","TRP":"W","TYR":"Y","VAL":"V"}
def parse(path):
    atoms=[]
    for l in open(path):
        if l.startswith('ATOM'):
            atoms.append((l[21],l[22:27].strip(),l[12:16].strip(),l[17:20].strip(),float(l[30:38]),float(l[38:46]),float(l[46:54])))
    return atoms
gen=parse(NEW+'/runs/s7_csp/smoke/5bv7.pdb')
ori=parse(NEW+'/runs/s7_csp/smoke/5bv7_original.pdb')
for name,d in (('generated',gen),('original(bridge)',ori)):
    chains={}
    for a in d: chains.setdefault(a[0],0)
    for a in d: chains[a[0]]+=1
    print(name,'chain atom counts:',chains)
# H3 region check on generated: chains? The writer reconstucts with original chain IDs?
# look at heavy chain residues and find numbering
for name,d in (('gen',gen),('ori',ori)):
    heavy=sorted({a[1] for a in d if a[0]=='C'},key=lambda k:(int(''.join(c for c in k if c.isdigit())),k))
    print(name,'chain C residues:',len(heavy),'first/last:',heavy[0],heavy[-1])
    between=[k for k in heavy if (k.isdigit() and 104<int(k)<118) or (k[:-1].isdigit() and 104<int(k[:-1])<118)]
    print(name,'tokens between 104 and 118:',between)
