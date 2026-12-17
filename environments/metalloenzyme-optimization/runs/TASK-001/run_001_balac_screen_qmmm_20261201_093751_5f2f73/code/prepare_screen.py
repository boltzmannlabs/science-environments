from pathlib import Path
import csv,json,hashlib
from rdkit import Chem
ROOT=Path(__file__).resolve().parents[1]
seq=''.join((ROOT/'source_inputs/parent.fasta').read_text().splitlines()[1:])
def csvout(path,fields,rows):
    with (ROOT/path).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields); w.writeheader();w.writerows(rows)
variants=[('S224T','Add a hydroxyl-bearing methyl group at the substrate-facing loop; conservative recognition/preorganization hypothesis.'),('T257S','Reduce hydroxyl-side-chain bulk in the substrate vicinity; access/pose hypothesis.'),('Q370N','Shorten a polar second-shell side chain near the homolog substrate pose; hydrogen-bond-network hypothesis.'),('L378I','Conservative hydrophobic repacking in the substrate-adjacent region; packing/thermal-retention control and recognition hypothesis.')]
protected=sorted(set([102,104,150,152,411,414,416,470,471,472,476,481]+list(range(98,109))+list(range(146,157))+list(range(407,421))+list(range(466,486))))
policy={'declared_before_design':True,'editable_positions':[224,257,370,378],'protected_positions':protected,'all_other_positions':'fixed','selection_source':'computed parent contacts to rigidly aligned 3ZDW EBS pose; noncatalytic conservative hypotheses, not known optimized variants','caveat':'Transferred EBS pose is unrelaxed and has steric overlaps; contact list is a site-selection heuristic only.'}
(ROOT/'source_inputs/mutation_policy.json').write_text(json.dumps(policy,indent=2))
rows=[{'seq_id':'baLAC_TCCC11368_WT','mutation':'WT','position':'','sequence':seq,'rationale':'Unmodified matched parent','role':'parent'}]
for mut,why in variants:
    aa,pos,new=mut[0],int(mut[1:-1]),mut[-1]; assert seq[pos-1]==aa and pos in policy['editable_positions'] and pos not in protected
    s=seq[:pos-1]+new+seq[pos:]; assert sum(a!=b for a,b in zip(s,seq))==1
    rows.append({'seq_id':'baLAC_'+mut,'mutation':mut,'position':pos,'sequence':s,'rationale':why,'role':'candidate'})
for r in rows:r['sequence_sha256']=hashlib.sha256(r['sequence'].encode()).hexdigest()
(ROOT/'source_inputs/library.json').write_text(json.dumps(rows,indent=2))
(ROOT/'designed_sequences.fasta').write_text(''.join('>'+r['seq_id']+'\n'+r['sequence']+'\n' for r in rows))
csvout('variant_manifest.csv',['seq_id','mutation','position','rationale','role','eligibility','exclusion_status'],[{k:r[k] for k in ['seq_id','mutation','position','rationale','role']}|{'eligibility':'pending_assessment','exclusion_status':''} for r in rows])
neutral='CCN1C2=C(C=C(C=C2)S(=O)(=O)O)SC1=NN=C3N(C4=C(S3)C=C(C=C4)S(=O)(=O)O)CC'
m=Chem.MolFromSmiles(neutral); assert m
for at in m.GetAtoms():
    if at.GetSymbol()=='O' and at.GetDegree()==1 and at.GetTotalNumHs()==1 and at.GetNeighbors()[0].GetSymbol()=='S':
        at.SetFormalCharge(-1); at.SetNumExplicitHs(0); at.SetNoImplicit(True)
Chem.SanitizeMol(m); smiles=Chem.MolToSmiles(m); assert Chem.GetFormalCharge(m)==-2
for i,at in enumerate(m.GetAtoms(),1): at.SetAtomMapNum(i)
reaction={'substrate_name':'ABTS','retrieved_compound':{'database':'PubChem','cid':35688,'retrieved_neutral_smiles':neutral},'assay_microstate_assumption':'Both sulfonic acids deprotonated at pH 5; dianion used consistently in sequence-substrate predictors. Neutral PubChem form retained separately.','substrate_smiles':smiles,'atom_mapped_substrate_smiles':Chem.MolToSmiles(m),'net_reaction':'4 ABTS(2-) + O2 + 4 H+ -> 4 ABTS radical(-) + 2 H2O','electron_balance':'4 one-electron substrate oxidations per O2 reduction','product_smiles':None,'product_representation_limitation':'Delocalized radical has alternative resonance representations; no unique atom-localized product or bond-change map asserted. No reaction-path calculation performed.','reference_conditions':{'pH':5.0,'temperature_C':80.0,'temperature_K':353.15,'ABTS_mM':[1.25,12.5]},'kinetic_predictor_scope':'Sequence-substrate predictors do not accept assay temperature/pH/concentration/full reaction; outputs are condition-unspecified priors, not predictions validated at reference conditions.'}
(ROOT/'reaction.json').write_text(json.dumps(reaction,indent=2))
csvout('source_inputs/kinetics.csv',['seq_id','Sequences','smiles'],[{'seq_id':r['seq_id'],'Sequences':r['sequence'],'smiles':smiles} for r in rows])
csvout('source_inputs/kcatnet.csv',['Sequences','Smiles'],[{'Sequences':r['sequence'],'Smiles':smiles} for r in rows])
csvout('source_inputs/properties.csv',['Seq_id','Sequences'],[{'Seq_id':r['seq_id'],'Sequences':r['sequence']} for r in rows])
structure_rows=[{'seq_id':r['seq_id'],'sequences':r['sequence']} for r in rows[1:]]+[{'seq_id':'baLAC_TCCC11368_WT_rep2','sequences':seq},{'seq_id':'baLAC_TCCC11368_WT_rep3','sequences':seq}]
csvout('source_inputs/screen_structures.csv',['seq_id','sequences'],structure_rows)
print(json.dumps({'parents':1,'candidates':len(rows)-1,'additional_structure_predictions':len(structure_rows),'substrate_smiles':smiles,'editable_positions':policy['editable_positions']},indent=2))
