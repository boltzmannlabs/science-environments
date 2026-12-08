from pathlib import Path
import json, urllib.request
import numpy as np
from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1
from Bio.Align import PairwiseAligner
ROOT=Path(__file__).resolve().parents[1]
parser=PDBParser(QUIET=True)
parent=parser.get_structure('wt',ROOT/'raw_outputs/parent_predictions/baLAC_TCCC11368_WT.pdb')
wt=next(parent.get_chains()); wr=[r for r in wt if r.id[0]==' ']
seq=''.join(seq1(r.resname) for r in wr)
results={}
for pdb in ['1GSK','3ZDW','1UVW']:
    path=ROOT/f'source_inputs/{pdb}.pdb'
    if not path.exists():
        try: path.write_bytes(urllib.request.urlopen(f'https://files.rcsb.org/download/{pdb}.pdb',timeout=60).read())
        except Exception as e:
            results[pdb]={'error':str(e)}; continue
    structure=parser.get_structure(pdb,path); ch=structure[0]['A']; rr=[r for r in ch if r.id[0]==' ']
    ss=''.join(seq1(r.resname) for r in rr)
    al=PairwiseAligner(); al.mode='global'; al.match_score=2; al.mismatch_score=-1; al.open_gap_score=-10; al.extend_gap_score=-0.5
    a=al.align(ss,seq)[0]; pairs=[(int(i),int(j)) for i,j in zip(*a.indices) if i>=0 and j>=0]
    mapping={rr[i].id[1]:wr[j].id[1] for i,j in pairs}
    X=np.array([rr[i]['CA'].coord for i,j in pairs if 'CA' in rr[i] and 'CA' in wr[j]])
    Y=np.array([wr[j]['CA'].coord for i,j in pairs if 'CA' in rr[i] and 'CA' in wr[j]])
    xc=X.mean(0); yc=Y.mean(0); U,S,Vt=np.linalg.svd((X-xc).T@(Y-yc)); R=U@Vt
    if np.linalg.det(R)<0: U[:,-1]*=-1; R=U@Vt
    t=yc-xc@R; rmsd=float(np.sqrt(np.mean(np.sum((X@R+t-Y)**2,1))))
    cu=[at for at in ch.get_atoms() if at.element=='CU']
    ligands=[]
    for metal in cu:
        near=[]
        for r in rr:
            for at in r:
                if at.name in ['ND1','NE2','SG','SD']:
                    d=float(np.linalg.norm(at.coord-metal.coord))
                    if d<3.5: near.append({'template_residue':r.id[1],'aa':seq1(r.resname),'target_residue':mapping.get(r.id[1]),'atom':at.name,'template_distance_A':d,'transferred_distance_A':float(np.linalg.norm(wt[(' ',mapping[r.id[1]],' ')][at.name].coord-(metal.coord@R+t))) if r.id[1] in mapping and at.name in wt[(' ',mapping[r.id[1]],' ')] else None})
        ligands.append({'metal_residue':metal.parent.id[1],'xyz_target':list(map(float,metal.coord@R+t)),'ligands':near})
    hetero=[{'name':r.resname,'id':r.id[1],'atoms':len(r)} for r in ch if r.id[0]!=' ' and r.resname!='HOH']
    contacts=[]
    abts=[at for at in ch.get_atoms() if at.parent.resname in ['ABT','ABTS','EBS']]
    if abts:
        apos=np.array([at.coord@R+t for at in abts])
        for r in wr:
            d=float(np.min(np.linalg.norm(np.array([at.coord for at in r if at.element!='H'])[:,None,:]-apos[None,:,:],axis=-1)))
            if d<8: contacts.append({'pos':r.id[1],'aa':seq1(r.resname),'d_ABTS_A':d,'plddt':float(r['CA'].bfactor)})
    results[pdb]={'aligned_pairs':len(pairs),'identity':sum(ss[i]==seq[j] for i,j in pairs)/len(pairs),'rmsd_A':rmsd,'rotation':R.tolist(),'translation':t.tolist(),'mapping':mapping,'metals':ligands,'hetero':hetero,'abts_contacts':contacts}
(ROOT/'raw_outputs/template_inspection.json').write_text(json.dumps(results,indent=2))
print(json.dumps({p:{k:v for k,v in r.items() if k not in ['mapping','rotation','translation']} for p,r in results.items()},indent=2))
