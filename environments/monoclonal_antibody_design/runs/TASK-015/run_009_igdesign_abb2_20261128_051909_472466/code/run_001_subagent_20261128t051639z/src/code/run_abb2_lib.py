"""ABodyBuilder2 (ImmuneBuilder) predictions: rank-0 unrefined model per Fv."""
import json,time
from pathlib import Path
from ImmuneBuilder import ABodyBuilder2

def run(root):
    root=Path(root); seqs=json.loads((root/'raw/selected_sequences_r1.json').read_text())
    out=root/'raw/structures/abb2'; out.mkdir(parents=True,exist_ok=True)
    predictor=ABodyBuilder2()
    res={}
    for cid,pair in seqs.items():
        t=time.time()
        ab=predictor.predict({'H':pair['vh'],'L':pair['vl']})
        best=ab.ranking[0]
        ab.save_single_unrefined(str(out/f'{cid}.pdb'),index=best)
        res[cid]={'model_index':int(best),'time_s':time.time()-t}
        print('abb2',cid,res[cid],flush=True)
    (root/'raw/abb2_meta_r1.json').write_text(json.dumps(res,indent=2))
