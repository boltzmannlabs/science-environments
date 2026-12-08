from pathlib import Path
import json,csv,hashlib,copy,itertools,zipfile
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
from Bio.PDB import PDBParser,PDBIO,Structure,Model,Chain,Residue,Atom
from Bio.SeqUtils import seq1
ROOT=Path(__file__).resolve().parents[1]
P=PDBParser(QUIET=True)
lib=json.loads((ROOT/'source_inputs/library.json').read_text())
ref=P.get_structure('template',ROOT/'source_inputs/1GSK.pdb')[0]['A']
inspection=json.loads((ROOT/'raw_outputs/template_inspection.json').read_text())['1GSK']
mp={int(k):v for k,v in inspection['mapping'].items()}
sites=[]
for mi,item in enumerate(inspection['metals']):
    coords=[a for a in ref.get_atoms() if a.element=='CU'][mi].coord
    donors=[d for d in item['ligands'] if d['template_distance_A']<2.7 or d['atom']=='SD']
    sites.append({'site':['T1','T3a','T3b','T2'][mi],'residue_number':601+mi,'donors':donors,'source_xyz':coords.tolist(),'oxidation_state_assumption':2,'geometry':['distorted trigonal with weak axial Met','trinuclear_cluster_member_three_histidines','trinuclear_cluster_member_three_histidines','two_histidines_plus_unresolved_oxygen_ligands'][mi]})
# Comparison structures: WT1 + WT2 + WT3 + four independently predicted mutants.
paths=[ROOT/'raw_outputs/parent_predictions/baLAC_TCCC11368_WT.pdb']+sorted((ROOT/'raw_outputs/screen/predictions').glob('*.pdb'))
all_metrics=[]
for path in paths:
    sid=path.stem; st=P.get_structure(sid,path)
    for residue in st.get_residues():
        for atom in list(residue):
            if atom.element in ['H','D']:residue.detach_child(atom.id)
    chain=next(st.get_chains()); rr=[r for r in chain if r.id[0]==' ']
    sequence=''.join(seq1(r.resname) for r in rr)
    target=lib[0] if 'WT' in sid else next(r for r in lib if r['seq_id']==sid)
    assert sequence==target['sequence'] and [r.id[1] for r in rr]==list(range(1,499))
    mapping_rows=[{'canonical_position':r.id[1],'chain':chain.id,'structure_residue_number':r.id[1],'insertion_code':r.id[2].strip(),'amino_acid':seq1(r.resname)} for r in rr]
    with (ROOT/f'structures/{sid}_residue_map.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(mapping_rows[0]));w.writeheader();w.writerows(mapping_rows)
    # Alignment uses conserved donor atoms only, avoiding poorly aligned remote loops.
    D=[d for s in sites for d in s['donors']]
    X=np.array([ref[(' ',d['template_residue'],' ')][d['atom']].coord for d in D],float)
    Y=np.array([chain[(' ',d['target_residue'],' ')][d['atom']].coord for d in D],float)
    xc=X.mean(0);yc=Y.mean(0);U,_,Vt=np.linalg.svd((X-xc).T@(Y-yc));R=U@Vt
    if np.linalg.det(R)<0:U[:,-1]*=-1;R=U@Vt
    t=yc-xc@R
    m=[]
    for site in sites:
        start=np.array(site['source_xyz'])@R+t
        coords=np.array([chain[(' ',d['target_residue'],' ')][d['atom']].coord for d in site['donors']],float)
        distances=np.array([d['template_distance_A'] for d in site['donors']])
        # Refinement is a geometric least-squares fit only, NOT an energetic or quantum calculation.
        def residual(x):return np.r_[(np.linalg.norm(coords-x,axis=1)-distances),0.15*(x-start)]
        fit=least_squares(residual,start,xtol=1e-12,ftol=1e-12,gtol=1e-12)
        assert fit.success
        row=copy.deepcopy(site);row['raw_transferred_xyz']=start.tolist();row['refined_xyz']=fit.x.tolist()
        row['raw_distances_A']=np.linalg.norm(coords-start,axis=1).tolist();row['refined_distances_A']=np.linalg.norm(coords-fit.x,axis=1).tolist()
        row['max_raw_deviation_from_template_A']=float(np.max(abs(np.linalg.norm(coords-start,axis=1)-distances)))
        row['max_refined_deviation_from_template_A']=float(np.max(abs(np.linalg.norm(coords-fit.x,axis=1)-distances)))
        row['geometric_refinement_shift_A']=float(np.linalg.norm(fit.x-start))
        row['donor_donor_distances_A']=[float(np.linalg.norm(a-b)) for a,b in itertools.combinations(coords,2)]
        row['ligand_retained']=all(seq1(chain[(' ',d['target_residue'],' ')].resname)==d['aa'] for d in site['donors'])
        v=coords-fit.x; v/=np.linalg.norm(v,axis=1)[:,None]
        row['donor_Cu_donor_angles_deg']=[float(np.degrees(np.arccos(np.clip(np.dot(a,b),-1,1)))) for a,b in itertools.combinations(v,2)]
        row['coordination_number_protein_donors']=len(coords)
        m.append(row)
        residue=Residue.Residue(('H_CU',site['residue_number'],' '),'CU',' ')
        atom=Atom.Atom('CU',fit.x,0.,1.,' ','CU',10000+site['residue_number'],element='CU');residue.add(atom);chain.add(residue)
    outpath=ROOT/f'structures/{sid}_holo_geometric.pdb';io=PDBIO();io.set_structure(st);io.save(str(outpath))
    # Heavy-atom overlap diagnostic, not MolProbity; exclude same/adjacent residues and expected Cu contacts.
    heavy=[a for r in rr for a in r if a.element!='H'];xyz=np.array([a.coord for a in heavy]);pairs=cKDTree(xyz).query_pairs(2.0)
    clashes=[]
    for i,j in pairs:
        a,b=heavy[i],heavy[j];ra,rb=a.parent.id[1],b.parent.id[1]
        if abs(ra-rb)<=1:continue
        clashes.append({'residue_i':ra,'atom_i':a.name,'residue_j':rb,'atom_j':b.name,'distance_A':float(np.linalg.norm(xyz[i]-xyz[j]))})
    pos=target['position'] if target['role']=='candidate' else None
    local=[c for c in clashes if pos and (abs(c['residue_i']-pos)<=2 or abs(c['residue_j']-pos)<=2)]
    met={'seq_id':sid,'canonical_id':target['seq_id'],'sequence_sha256':hashlib.sha256(sequence.encode()).hexdigest(),'source_structure':str(path.relative_to(ROOT)),'source_pdb_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'holo_structure':str(outpath.relative_to(ROOT)),'sites':m,'donor_fit_rmsd_A':float(np.sqrt(np.mean(np.sum((X@R+t-Y)**2,axis=1)))),'mean_CA_plddt':float(np.mean([r['CA'].bfactor for r in rr])),'mutation_site_CA_plddt':float(chain[(' ',pos,' ')]['CA'].bfactor) if pos else None,'active_site_mean_CA_plddt':float(np.mean([chain[(' ',d['target_residue'],' ')]['CA'].bfactor for d in D])),'severe_nonlocal_heavy_overlaps_lt2A':clashes,'mutation_region_overlap_count':len(local),'seed':None,'seed_status':'Not exposed or returned by platform API; separate prediction records are not guaranteed independent seeds.'}
    all_metrics.append(met)
(ROOT/'raw_outputs/metallation_metrics.json').write_text(json.dumps(all_metrics,indent=2))
(ROOT/'structure_manifest.json').write_text(json.dumps({'method':'Canonical sequence-verified AlphaFold-family prediction, conserved donor alignment to experimental 1GSK followed by Cu-only geometric refinement','templates':['1GSK','3ZDW','1UVW'],'mapping_source':'raw_outputs/template_inspection.json','preparation_limits':['Apo predictions were metallated after inference, not explicitly holo-conditioned.','Cu-only refinement is circular for testing donor-distance fidelity; unrefined distances and donor-donor geometry are retained separately.','Cu oxidation labels are resting-oxidized Cu(II) assumptions, not calculations; native intermediate and reduced Cu(I) remain alternatives.','Histidine neutral with proton on noncoordinating nitrogen; C471 thiolate; methionine neutral. These states are specified but hydrogens are not added to the heavy-atom geometric models.','Bridging hydroxide/oxide and catalytic water identities/protonation not uniquely resolved; no water copied blindly from oxygen-bound homologs.','Models are not force-field-ready or QM/MM-ready.'],'structures':[{'seq_id':r['seq_id'],'path':r['holo_structure'],'residue_map':f"structures/{r['seq_id']}_residue_map.csv"} for r in all_metrics]},indent=2))
# Apo archive for matched, standard-residue-only protein quality analysis.
with zipfile.ZipFile(ROOT/'source_inputs/all_apo_structures.zip','w',zipfile.ZIP_DEFLATED) as z:
    for p in paths:z.write(p,p.name)
with zipfile.ZipFile(ROOT/'source_inputs/parent_replicates.zip','w',zipfile.ZIP_DEFLATED) as z:
    for p in paths:
        if 'WT' in p.name:z.write(p,p.name)
# New documented input format; do not alter existing prediction inputs.
reaction=json.loads((ROOT/'reaction.json').read_text())
with (ROOT/'source_inputs/catpred.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['Seq_id','Sequences','SMILES'])
    for row in lib:w.writerow([row['seq_id'],row['sequence'],reaction['substrate_smiles']])
print(json.dumps([{'id':x['seq_id'],'mean_CA_plddt':x['mean_CA_plddt'],'holo_copper_count':len(x['sites']),'overlaps_lt2A':len(x['severe_nonlocal_heavy_overlaps_lt2A']),'local_overlap_count':x['mutation_region_overlap_count'],'source_sha256':x['source_pdb_sha256']} for x in all_metrics],indent=2))
