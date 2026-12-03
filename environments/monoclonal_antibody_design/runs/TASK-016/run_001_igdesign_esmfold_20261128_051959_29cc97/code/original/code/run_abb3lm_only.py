"""ABB3-LM only: 11 Fv predictions with ProtT5 embeddings (cached weights)."""
import json,sys,time,torch
from pathlib import Path
RUN=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(RUN/'inputs/abb3_repo/src'))
from abodybuilder3.utils import string_to_input, output_to_pdb, add_atom37_to_output
from abodybuilder3.lightning_module import LitABB3
import ml_collections.config_dict.config_dict
torch.serialization.add_safe_globals([ml_collections.config_dict.config_dict.ConfigDict])

seqs=json.loads((RUN/'raw/selected_sequences_r1.json').read_text())
out=RUN/'raw/structures/abb3lm'; out.mkdir(parents=True,exist_ok=True)
module=LitABB3.load_from_checkpoint(str(RUN/'inputs/abb3_weights/language-loss/best_second_stage.ckpt'))
model=module.model.cuda(); model.eval()
from abodybuilder3.language.model import ProtT5
plm=ProtT5()
res={}
for cid,pair in seqs.items():
    t=time.time()
    ab=string_to_input(heavy=pair['vh'],light=pair['vl'])
    emb=plm.get_embeddings([pair['vh']],[pair['vl']])
    ab['single']=emb[0].unsqueeze(0)
    batch={k:(v.unsqueeze(0).cuda() if k not in ('single','pair') else v.cuda()) if isinstance(v,torch.Tensor) else v for k,v in ab.items()}
    with torch.no_grad():
        o=model(batch,batch['aatype'])
        o=add_atom37_to_output(o,ab['aatype'].cuda())
    (out/f'{cid}.pdb').write_text(output_to_pdb(o,ab))
    res[cid]={'time_s':time.time()-t}
    print('abb3lm',cid,res[cid],flush=True)
(RUN/'raw/abb3lm_meta.json').write_text(json.dumps(res,indent=2))
print('ALL DONE')
