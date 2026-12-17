"""Prepare a mapped TI1 hypothesis; preserve all source heavy coordinates."""
from pathlib import Path
import json, hashlib, math
import numpy as np
import biotite.structure as s
from biotite.structure.io import pdb, pdbx
from atomworks.io import parse
from atomworks.io.config import ParseConfig

base=Path(__file__).resolve().parent
project=base.parents[3]
source=project/'inputs/task_003/motif_seed.pdb'
out=base/'prepared'; out.mkdir(exist_ok=True)
arr=pdb.PDBFile.read(source).get_structure(model=1,extra_fields=['charge'],include_bonds=False)
arr=arr[~np.isin(arr.element,['H','D'])]
# Retain only required fragments plus ligand; all labels stay unchanged.
mask=np.zeros(len(arr),dtype=bool)
for ch,lo,hi in [('A',56,60),('A',83,85),('A',113,115),('B',145,147)]:
    mask|=(arr.chain_id==ch)&(arr.res_id>=lo)&(arr.res_id<=hi)
mask|=(arr.chain_id=='X')&(arr.res_id==1)&(arr.res_name=='bn1')
arr=arr[mask]
params=(project/'inputs/task_003/ligand_topology.txt').read_text().splitlines()
heavy=set(arr.atom_name[arr.res_name=='bn1'])
lig_bonds={}
for line in params:
    w=line.split()
    if w and w[0]=='BOND_TYPE' and w[1] in heavy and w[2] in heavy:
        lig_bonds[(w[1],w[2])]=s.BondType.AROMATIC if int(w[3])==4 else s.BondType(int(w[3]))
arr.bonds=s.connect_via_residue_names(arr,custom_bond_dict={'bn1':lig_bonds})
def idx(ch,r,an):
    hits=np.where((arr.chain_id==ch)&(arr.res_id==r)&(arr.atom_name==an))[0]
    assert len(hits)==1,(ch,r,an,hits)
    return int(hits[0])
ser=idx('A',58,'OG'); carbon=idx('X',1,'C1')
arr.bonds.add_bond(ser,carbon,s.BondType.SINGLE)
arr.charge[:]=0
arr.charge[idx('X',1,'O1')]=-1
arr.charge[idx('A',84,'NE2')]=1
arr.charge[idx('A',114,'OD2')]=-1
# Protein charge is state-specific: HIP(+1), Asp(-1); TI1 oxyanion(-1).
cif=pdbx.CIFFile()
pdbx.set_structure(cif,arr,data_block='task003_TI1',include_bonds=True)
block=cif['task003_TI1']
# Embed the exact custom component dictionary, including formal oxyanion charge.
lig=arr[arr.res_name=='bn1']
block['chem_comp']=pdbx.CIFCategory({'id':['bn1'],'type':['NON-POLYMER'],'name':['phenylacetate first tetrahedral intermediate ligand fragment'],'mon_nstd_flag':['y']})
block['chem_comp_atom']=pdbx.CIFCategory({
    'comp_id':['bn1']*len(lig),'atom_id':list(lig.atom_name),'type_symbol':list(lig.element),
    'charge':[str(int(x)) for x in lig.charge],
    'pdbx_leaving_atom_flag':['N']*len(lig),'pdbx_aromatic_flag':['Y' if an in {a for pair,typ in lig_bonds.items() if typ==s.BondType.AROMATIC for a in pair} else 'N' for an in lig.atom_name],
    'model_Cartn_x':[str(float(x)) for x in lig.coord[:,0]],'model_Cartn_y':[str(float(x)) for x in lig.coord[:,1]],'model_Cartn_z':[str(float(x)) for x in lig.coord[:,2]],
    'pdbx_model_Cartn_x_ideal':[str(float(x)) for x in lig.coord[:,0]],'pdbx_model_Cartn_y_ideal':[str(float(x)) for x in lig.coord[:,1]],'pdbx_model_Cartn_z_ideal':[str(float(x)) for x in lig.coord[:,2]],
})
bb=list(lig_bonds.items())
block['chem_comp_bond']=pdbx.CIFCategory({'comp_id':['bn1']*len(bb),'atom_id_1':[pair[0] for pair,t in bb],'atom_id_2':[pair[1] for pair,t in bb],'value_order':['AROM' if t==s.BondType.AROMATIC else {1:'SING',2:'DOUB',3:'TRIP'}[int(t)] for pair,t in bb],'pdbx_aromatic_flag':['Y' if t==s.BondType.AROMATIC else 'N' for pair,t in bb]})
path=out/'TI1_motif_explicit.cif';cif.write(path)
# Check serialization preserves identities, heavy coordinates and explicit cross-residue bond.
back=pdbx.get_structure(pdbx.CIFFile.read(path),model=1,include_bonds=True,extra_fields=['charge'])
assert np.allclose(back.coord,arr.coord,rtol=0,atol=0.00001)
assert np.array_equal(back.atom_name,arr.atom_name)
assert np.array_equal(back.chain_id,arr.chain_id)
assert np.array_equal(back.res_id,arr.res_id)
assert back.bonds.get_bond_count()==arr.bonds.get_bond_count()
record={'source':str(source),'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'output':str(path),'output_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'heavy_atoms':len(arr),'protein_residues':len(set(zip(arr.chain_id[arr.res_name!='bn1'],arr.res_id[arr.res_name!='bn1']))),'source_heavy_coordinates_unchanged':True,'serine_attachment':{'atoms':['A58:OG','X1:bn1:C1'],'order':1,'angstrom':float(np.linalg.norm(arr.coord[ser]-arr.coord[carbon]))},'preparation_decisions':['Explicit TI1 modeling hypothesis, not inferred from proximity alone','Remove source hydrogens; Ser OG neutral with two bonds, ligand O1 negative, histidine doubly protonated hypothesis (NE2 +1), Asp OD2 negative','Original ligand atom names and lower-case bn1 retained; not mapped onto an unrelated CCD code','Nonideal near-tetrahedral source geometry retained, not claimed relaxed','Formal catalytic-site charge is -1; backbone termini/capping unresolved for complete-protein refinement'], 'atomworks_parse_status':'not_attempted'}
(out/'preparation_decisions.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2),flush=True)
parsed=parse(path,config=ParseConfig(add_missing_atoms=False,fix_arginines=False,hydrogen_policy='remove',build_assembly=None))
print('parsed_keys',list(parsed),flush=True)
pa=parsed['asym_unit']
print('parsed_atoms',len(pa),'bonds',pa.bonds.get_bond_count(),flush=True)
# Exact source identifiers may be in auth annotations; report actual parser labels.
print('annotations',pa.get_annotation_categories(),flush=True)
record['atomworks_parse_status']='completed'
record['parsed_atom_count']=len(pa)
record['parsed_bond_count']=pa.bonds.get_bond_count()
(out/'preparation_decisions.json').write_text(json.dumps(record,indent=2)+'\n')
selection={f'{ch}{r}':'ALL' for ch,lo,hi in [('A',56,60),('A',83,85),('A',113,115),('B',145,147)] for r in range(lo,hi+1)}
selection['bn1']='ALL'
spec={'task003':{'input':str(path),'contig':'40-45,A56-60,25-30,A83-85,25-30,A113-115,25-30,B145-147,35-45','ligand':'bn1','select_fixed_atoms':selection,'select_unfixed_sequence':False,'redesign_motif_sidechains':False,'infer_ori_strategy':'com'}}
(out/'rfd3_input.json').write_text(json.dumps(spec,indent=2)+'\n')
