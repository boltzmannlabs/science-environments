"""Input-only audit; never mutates sources or constructs simulation coordinates."""
import csv, hashlib, itertools, json, math, sys
from pathlib import Path
from datetime import datetime, timezone
from Bio import SeqIO, __version__ as bio_version
from Bio.Data.PDBData import protein_letters_3to1

ROOT = Path(__file__).resolve().parents[1]
SRC = Path('<original input environment>/inputs/task_001')
OUT = ROOT/'analysis'/'resume_audit'
OUT.mkdir(exist_ok=True)
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def save(name, obj):
    (OUT/name).write_text(json.dumps(obj,indent=2,allow_nan=False)+'\n')
def csvwrite(name, rows, fields):
    with (OUT/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
def pdbread(p):
    atoms=[]; residues={}
    for line_num, s in enumerate(p.read_text().splitlines(),1):
        if s[:6].strip() != 'ATOM': continue
        a=dict(line=line_num,serial=int(s[6:11]),atom=s[12:16].strip(),altloc=s[16].strip(),resname=s[17:20],chain=s[21],resnum=int(s[22:26]),icode=s[26].strip(),x=float(s[30:38]),y=float(s[38:46]),z=float(s[46:54]),element=s[76:78].strip())
        atoms.append(a)
        key=(a['chain'],a['resnum'],a['icode'])
        residues.setdefault(key,{'resname':a['resname'],'atoms':{}})['atoms'][a['atom']]=a
    return atoms,residues
def dist(a,b):return math.dist([a[k] for k in ('x','y','z')],[b[k] for k in ('x','y','z')])
parent={r.id:str(r.seq) for r in SeqIO.parse(SRC/'parent_sequences.fasta','fasta')}
fixed={r.id:str(r.seq) for r in SeqIO.parse(SRC/'fixed_sequences.fasta','fasta')}
edits=json.loads((SRC/'sequence_edits.json').read_text())
atoms,res=pdbread(SRC/'parent_HL.pdb')
reference_atoms,reference=pdbread(ROOT/'inputs'/'4NYL_authoritative.pdb')
checks=[]
for e in edits['edits']:
    ch=e['chain']; i=e['sequence_position']; r=res[(ch,i,'')]
    checks.append({**e,'parent_letter':parent[ch][i-1],'fixed_letter':fixed[ch][i-1],'coordinate_resname':r['resname'],'coordinate_resnum':i,'verified':parent[ch][i-1]==e['from'] and fixed[ch][i-1]==e['to'] and protein_letters_3to1[r['resname']]==e['from']})
assert all(e['verified'] for e in checks)
observed_diff=[dict(chain=ch,position=i+1,parent=a,fixed=b) for ch in parent for i,(a,b) in enumerate(zip(parent[ch],fixed[ch])) if a!=b]
assert len(observed_diff)==len(checks)
assert all(len(parent[c])==len(fixed[c]) for c in parent)
resmap=[];mismatches=[];chains={}
for ch in parent:
    numbers=sorted(k[1] for k in res if k[0]==ch)
    missing=[i for i in range(1,len(parent[ch])+1) if (ch,i,'') not in res]
    chains[ch]={'full_polymer_length':len(parent[ch]),'observed_residue_count':len(numbers),'observed_min':min(numbers),'observed_max':max(numbers),'internal_missing':[i for i in missing if min(numbers)<i<max(numbers)],'unobserved_sequence_positions':missing,'observed_atom_count':sum(a['chain']==ch for a in atoms)}
    for i,(p,f) in enumerate(zip(parent[ch],fixed[ch]),1):
        r=res.get((ch,i,''));letter=protein_letters_3to1.get(r['resname']) if r else None
        if r and letter!=p:mismatches.append((ch,i,p,letter))
        resmap.append(dict(chain=ch,full_polymer_position=i,parent=p,fixed=f,coordinate_resnum=i if r else '',icode='',coordinate_resname=r['resname'] if r else '',coordinate_present=bool(r),simulation_residue_index='',antibody_numbering='UNASSIGNED'))
assert not mismatches
csvwrite('residue_map.csv',resmap,list(resmap[0]))
csvwrite('atom_map.csv',[{**a,'full_polymer_position':a['resnum'],'simulation_atom_index':''} for a in atoms],list(atoms[0])+['full_polymer_position','simulation_atom_index'])
# Broad, conservative bond-length checks for severe observed backbone defects.
bonds=[]; missing_backbone=[]
for key,r in res.items():
    for an in ('N','CA','C','O'):
        if an not in r['atoms']:missing_backbone.append({'chain':key[0],'resnum':key[1],'atom':an})
    for an,bn in [('N','CA'),('CA','C'),('C','O')]:
        if an in r['atoms'] and bn in r['atoms']:
            d=dist(r['atoms'][an],r['atoms'][bn]);bonds.append(dict(chain=key[0],resnum=key[1],atom1=an,next_resnum=key[1],atom2=bn,distance_A=d,severe_outlier=not 1.0<=d<=1.8))
    nk=(key[0],key[1]+1,'')
    if nk in res and 'C' in r['atoms'] and 'N' in res[nk]['atoms']:
        d=dist(r['atoms']['C'],res[nk]['atoms']['N']);bonds.append(dict(chain=key[0],resnum=key[1],atom1='C',next_resnum=nk[1],atom2='N',distance_A=d,severe_outlier=not 1.0<=d<=1.8))
csvwrite('backbone_bonds.csv',bonds,list(bonds[0]))
# Same-coordinate comparison to authoritative structure, avoiding any outcome records.
comparison=[]
for a in atoms:
    key=(a['chain'],a['resnum'],a['icode']);r=reference.get(key)
    if r and a['atom'] in r['atoms']:
        ref=r['atoms'][a['atom']]
        comparison.append(dict(chain=a['chain'],resnum=a['resnum'],atom=a['atom'],resname_match=a['resname']==r['resname'],displacement_A=dist(a,ref)))
csvwrite('authoritative_atom_comparison.csv',comparison,list(comparison[0]))
cys=[(k,r['atoms']['SG']) for k,r in res.items() if r['resname']=='CYS' and 'SG' in r['atoms']]
disulfides=[]
for (ka,a),(kb,b) in itertools.combinations(cys,2):
    d=dist(a,b)
    if 1.8<=d<=2.3:disulfides.append({'chain1':ka[0],'resnum1':ka[1],'chain2':kb[0],'resnum2':kb[1],'sg_distance_A':d,'assignment':'geometric candidate; requires topology verification'})
original_hashes=json.loads((ROOT/'inputs'/'input_hashes.json').read_text())
hash_checks={n:dict(source_sha256=sha(SRC/n),copy_sha256=sha(ROOT/'inputs'/n),recorded_sha256=h,unchanged=(sha(SRC/n)==sha(ROOT/'inputs'/n)==h)) for n,h in original_hashes.items()}
severe=[b for b in bonds if b['severe_outlier']]
summary={'timestamp_utc':datetime.now(timezone.utc).isoformat(),'implementation':{'python':sys.version,'biopython':bio_version},'status':'INPUT_AUDIT_ONLY','input_hash_checks':hash_checks,'sequence_edits':checks,'sequence_mismatches':mismatches,'chains':chains,'observed_total_atoms':len(atoms),'observed_total_residues':len(res),'disulfide_candidates':disulfides,'backbone_check':{'broad_allowed_distance_A':[1.0,1.8],'total_tested_bonds':len(bonds),'severe_outlier_count':len(severe),'severe_examples':severe[:12],'missing_backbone_atoms':missing_backbone},'authoritative_reference':{'url':'https://files.rcsb.org/download/4NYL.pdb','local_path':str(ROOT/'inputs'/'4NYL_authoritative.pdb'),'sha256':sha(ROOT/'inputs'/'4NYL_authoritative.pdb'),'matched_atom_count':len(comparison),'max_same_atom_displacement_A':max(x['displacement_A'] for x in comparison),'nonidentical_coordinate_count':sum(x['displacement_A']>0.002 for x in comparison)},'production_ns_executed':0,'production_coordinates_prepared':False,'loop_builder_from_previous_attempt':'NOT USED; not a validated loop-closure procedure'}
save('input_audit.json',summary)
print(json.dumps(summary,indent=2))
