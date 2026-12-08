"""Bounded heavy-atom preparation; no dynamics or protonation assignment."""
import json, time, importlib.metadata
from pathlib import Path
from Bio import SeqIO
from Bio.Data.PDBData import protein_letters_1to3, protein_letters_3to1
from pdbfixer import PDBFixer
from pdbfixer.pdbfixer import Sequence
from openmm import Platform, unit
from openmm.app import PDBFile
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'prepared'/'pdbfixer_candidate';OUT.mkdir(exist_ok=True)
start=time.monotonic()
f=PDBFixer(filename=str(ROOT/'inputs'/'parent_HL.pdb'),platform=Platform.getPlatformByName('CPU'))
seq={r.id:str(r.seq) for r in SeqIO.parse(ROOT/'inputs'/'parent_sequences.fasta','fasta')}
fix={r.id:str(r.seq) for r in SeqIO.parse(ROOT/'inputs'/'fixed_sequences.fasta','fasta')}
f.sequences=[Sequence(ch,[protein_letters_1to3[x] for x in s]) for ch,s in seq.items()]
f.findMissingResidues()
all_missing={str(k):v for k,v in f.missingResidues.items()}
# Retain only internal residues: explicit resolved fragment boundaries.
chains=list(f.topology.chains())
f.missingResidues={k:v for k,v in f.missingResidues.items() if 0<k[1]<len(list(chains[k[0]].residues()))}
internal_missing={str(k):v for k,v in f.missingResidues.items()}
assert list(f.missingResidues.values())==[['SER','SER','LYS','SER','THR','SER','GLY']], internal_missing
f.applyMutations(['LEU-108-HIS'],'H')
f.applyMutations(['GLN-89-HIS','TYR-91-HIS'],'L')
f.findMissingAtoms()
missing_atoms=[{'chain':r.chain.id,'resnum':r.id,'resname':r.name,'atoms':[a.name for a in aa]} for r,aa in f.missingAtoms.items()]
f.addMissingAtoms(seed=73291)
# Assign known polymer indices explicitly; observed boundaries are preserved.
expected={'H':list(range(1,220)),'L':list(range(2,213))}
for ch in f.topology.chains():
    rr=list(ch.residues());assert len(rr)==len(expected[ch.id])
    for r,i in zip(rr,expected[ch.id]):
        r.id=str(i)
        assert protein_letters_3to1[r.name]==fix[ch.id][i-1], (ch.id,i,r.name)
ss=[]
for a,b in f.topology.bonds():
    if a.name=='SG' and b.name=='SG':
        ss.append([a.residue.chain.id,int(a.residue.id),b.residue.chain.id,int(b.residue.id)])
assert len(ss)==4,ss
path=OUT/'W1_repaired_heavy_atoms.pdb'
with path.open('w') as h:PDBFile.writeFile(f.topology,f.positions,h,keepIds=True)
# Read the actual serialized candidate back and verify identities and bonds.
reread=PDBFile(str(path))
assert reread.topology.getNumResidues()==430
assert len([1 for a,b in reread.topology.bonds() if a.name==b.name=='SG'])==4
result={'status':'HEAVY_ATOM_CANDIDATE_ONLY','implementation':{'pdbfixer':importlib.metadata.version('pdbfixer'),'platform':'CPU','seed':73291},'elapsed_seconds':time.monotonic()-start,'all_detected_missing_residues':all_missing,'rebuilt_internal_residues':internal_missing,'resolved_boundaries':{'H':[1,219],'L':[2,212]},'changes':['H108 LEU->HIS','L89 GLN->HIS','L91 TYR->HIS','rebuilt H135-141 SSKSTSG','rebuilt missing heavy atoms','terminal OXT atoms added where required by PDBFixer'],'missing_atoms_before_build':missing_atoms,'residue_count':reread.topology.getNumResidues(),'atom_count':reread.topology.getNumAtoms(),'disulfide_bonds':ss,'hydrogens_added':False,'terminal_treatment':'Uncapped observed boundaries; final charge and titration treatment NOT FROZEN','solvated':False,'production_ready':False,'qc_note':'Sequence and four disulfides checked; loop closure/stereochemistry/full structural QC still required. PDBFixer repair is a modeled adaptation, not experimental coordinates.','output_path':str(path)}
(OUT/'preparation_log.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
