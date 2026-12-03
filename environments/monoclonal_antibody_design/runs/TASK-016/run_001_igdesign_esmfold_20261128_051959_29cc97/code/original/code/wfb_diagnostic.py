"""WF-B sensitivity diagnostic: use each predictor's own prediction of the
unmodified native Fv as the Kabsch reference target, applied identically to
all candidates. Explicitly labelled non-comparable to released crystal values."""
import json
from pathlib import Path
import numpy as np
from compute_scrmsd import parse_ca, find, kabsch, region_rows, RUN, VH, VL, REG

def main():
    seqs=json.loads((RUN/'raw/selected_sequences_r1.json').read_text())
    out={}
    for pred in ('esmfold','abb2','abb3','abb3lm'):
        pdbdir=RUN/f'raw/structures/{pred}'
        ref_pdb=pdbdir/'reference.pdb'
        if not ref_pdb.exists():
            out[pred]={'status':'unavailable','reason':'native reference prediction absent'}
            continue
        ch=parse_ca(ref_pdb)
        refvh=refvl=None
        for ent in ch.values():
            if refvh is None: refvh=find(VH,ent)
            if refvl is None: refvl=find(VL,ent)
        if refvh is None or refvl is None:
            out[pred]={'status':'unavailable','reason':'native sequence not found in own prediction'}
            continue
        ref=np.vstack([refvh,refvl]); rows={}
        for pdb in sorted(pdbdir.glob('*.pdb')):
            if pdb.stem=='reference': continue
            cid=pdb.stem; pair=seqs[cid]
            c=parse_ca(pdb)
            vh=vl=None
            for ent in c.values():
                if vh is None: vh=find(pair['vh'],ent)
                if vl is None: vl=find(pair['vl'],ent)
            if vh is None or vl is None or len(vh)!=122 or len(vl)!=108:
                rows[cid]={'error':'chain match failed'}; continue
            fit,fv=kabsch(np.vstack([vh,vl]),ref)
            r=region_rows(fit,ref); r['fv']=fv; rows[cid]=r
        out[pred]={'status':'computed','reference':'predictor_self_native','comparability':'non_comparable_to_released_crystal','rows':rows}
    (RUN/'raw/wfb_self_reference_metrics_r1.json').write_text(json.dumps(out,indent=2))
    with open(RUN/'tslp_results/wfb_comparison.csv','w') as f:
        f.write('predictor,scope,comparability,status\n')
        for pred,d in out.items():
            f.write(f'{pred},predictor-self-reference,{d.get("comparability","non_comparable_to_released_crystal")},{d["status"]}\n')
    print('WF-B diagnostic:',{k:v['status'] for k,v in out.items()})

if __name__=='__main__': main()
