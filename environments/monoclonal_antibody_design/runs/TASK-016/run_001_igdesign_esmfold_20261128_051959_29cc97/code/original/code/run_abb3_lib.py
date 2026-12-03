"""ABodyBuilder3 onehot / ABB3-LM (ProtT5) predictions using official ckpts
from Zenodo 11354577 and Exscientia/abodybuilder3 source."""
import json,sys,time,torch
from pathlib import Path

def run(root,variant):
    root=Path(root)
    seqs=json.loads((root/'raw/selected_sequences_r1.json').read_text())
    repo=root/'inputs/abb3_repo/src'
    sys.path.insert(0,str(repo))
    ck=root/'inputs/abb3_weights'
    out=root/f'raw/structures/{variant}'; out.mkdir(parents=True,exist_ok=True)
    from abodybuilder3.utils import string_to_input, output_to_pdb, add_atom37_to_output
    from abodybuilder3.lightning_module import LitABB3
    import ml_collections.config_dict.config_dict
    torch.serialization.add_safe_globals([ml_collections.config_dict.config_dict.ConfigDict])
    ckpt = ck/'plddt-loss/best_second_stage.ckpt' if variant=='abb3' else ck/'language-loss/best_second_stage.ckpt'
    use_plm = variant=='abb3lm'
    module=LitABB3.load_from_checkpoint(str(ckpt))
    model=module.model.cuda(); model.eval()
    plm=None
    if use_plm:
        from abodybuilder3.language.model import ProtT5
        plm=ProtT5()
    res={}
    for cid,pair in seqs.items():
        t=time.time()
        ab=string_to_input(heavy=pair['vh'],light=pair['vl'])
        if use_plm:
            emb=plm.get_embeddings([pair['vh']],[pair['vl']])
            ab['single']=emb[0].unsqueeze(0)
        batch={}
        for k,v in ab.items():
            if isinstance(v,torch.Tensor):
                batch[k]=v.unsqueeze(0).cuda() if k not in ('single','pair') else v.cuda()
            else: batch[k]=v
        with torch.no_grad():
            o=model(batch,batch['aatype'])
            o=add_atom37_to_output(o,ab['aatype'].cuda())
        (out/f'{cid}.pdb').write_text(output_to_pdb(o,ab))
        res[cid]={'time_s':time.time()-t}
        print(variant,cid,res[cid],flush=True)
    (root/f'raw/{variant}_meta_r1.json').write_text(json.dumps(res,indent=2))
