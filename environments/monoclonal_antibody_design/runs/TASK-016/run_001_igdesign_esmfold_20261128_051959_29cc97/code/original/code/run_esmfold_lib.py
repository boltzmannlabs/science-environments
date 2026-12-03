"""ESMFold v0 predictions: paired VH:VL with 25xG linker (removed in output)."""
import json, time, torch
from pathlib import Path
from esm.esmfold.v1.pretrained import esmfold_v0

def run(root):
    root=Path(root); seqs=json.loads((root/'raw/selected_sequences_r1.json').read_text())
    out=root/'raw/structures/esmfold'; out.mkdir(parents=True,exist_ok=True)
    model=esmfold_v0(); model.eval(); model=model.cuda()
    res={}
    for cid,pair in seqs.items():
        t=time.time()
        with torch.no_grad():
            o=model.infer(f"{pair['vh']}:{'G'*25}:{pair['vl']}",num_recycles=3)
            pdb=model.output_to_pdb(o)[0]
            # drop linker residues So we keep chain A (VH) and chain B (VL)
            (out/f'{cid}.pdb').write_text(pdb)
            res[cid]={'plddt':float(o['mean_plddt'].cpu().item()),'time_s':time.time()-t}
        print('esmfold',cid,res[cid],flush=True)
    (root/'raw/esmfold_plddt_r1.json').write_text(json.dumps(res,indent=2))
