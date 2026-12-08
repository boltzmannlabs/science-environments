"""Compare residue-level stereochemical outliers with input coordinates, no MD."""
import os,json,csv,io
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'analysis/residual_review';OUT.mkdir(exist_ok=True)
os.environ['MMTBX_CCP4_MONOMER_LIB']=str(ROOT/'tooling/standard_monomers')
import iotbx.pdb
from mmtbx.validation.ramalyze import ramalyze
from mmtbx.validation.rotalyze import rotalyze
files={'parent':ROOT/'inputs/parent_HL.pdb','W1_before_cctbx':ROOT/'prepared/internal_relaxed_v3/W1_static_refined_heavy_atoms.pdb','W1_current':ROOT/'prepared/cctbx_refined/W1_geometry.pdb'}
allrows=[];lookup={};summaries={}
for name,path in files.items():
    h=iotbx.pdb.input(file_name=str(path)).construct_hierarchy()
    records={};summaries[name]={}
    for kind,cls in [('ramachandran',ramalyze),('rotamer',rotalyze)]:
        v=cls(pdb_hierarchy=h,outliers_only=False,out=io.StringIO(),quiet=True)
        rows=[]
        for x in v.results:
            row={'structure':name,'validator':kind,'chain':x.chain_id.strip(),'position':int(x.resseq),'resname':x.resname,'outlier':bool(x.outlier),'score':float(x.score)}
            for a in ['phi','psi','rotamer_name','chi_angles']:
                if hasattr(x,a):
                    value=getattr(x,a)
                    if hasattr(value,'__iter__') and not isinstance(value,str):value=list(value)
                    row[a]=value
            rows.append(row);records[kind,row['chain'],row['position']]=row
        summaries[name][kind]={'assessable_residues':len(rows),'outliers':sum(r['outlier'] for r in rows)};allrows.extend(rows)
    lookup[name]=records
review=[]
selections=json.loads((ROOT/'analysis/non_md/numbering_and_selections.json').read_text())
for (kind,ch,pos),row in lookup['W1_current'].items():
    if not row['outlier']:continue
    p=lookup['parent'].get((kind,ch,pos));b=lookup['W1_before_cctbx'].get((kind,ch,pos))
    region=next((name for name,nums in selections['CDR_RMSD_residues'].items() if name.startswith(ch) and pos in nums),'other_framework_or_constant')
    origin='unassessable_in_parent_missing_atoms_or_residue' if p is None else ('already_outlier_in_parent' if p['outlier'] else 'not_outlier_in_parent')
    review.append({**row,'region':region,'parent_assessable':p is not None,'parent_outlier':None if p is None else p['outlier'],'parent_score':None if p is None else p['score'],'before_cctbx_outlier':None if b is None else b['outlier'],'origin_classification':origin})
(OUT/'all_residue_evaluations.json').write_text(json.dumps(allrows,indent=2)+'\n')
(OUT/'residual_outlier_review.json').write_text(json.dumps({'summaries':summaries,'outliers':review,'interpretation':'A parent outlier is not automatically correct, and an idealized model is not experimental evidence. Parent residues lacking complete sidechains cannot be classified as rotamer nonoutliers.'},indent=2)+'\n')
with (OUT/'residual_outliers.csv').open('w',newline='') as f:
    fields=['validator','chain','position','resname','region','origin_classification','score','parent_score','phi','psi','rotamer_name','chi_angles']
    w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');w.writeheader();w.writerows(review)
print(json.dumps({'summaries':summaries,'outliers':review},indent=2))
