import torch
ck=torch.load('checkpoints/complex_structure_prediction.ckpt',map_location='cpu',weights_only=False)
if isinstance(ck,dict):
    print('keys:',list(ck.keys())[:10])
    cfg=ck.get('hyper_parameters') or ck.get('config') or {}
    if isinstance(cfg,dict):
        for k in ('pep_seq','pep_struct','struct_only','backbone_only','cdr_type','paratope'):
            print(k,'=',cfg.get(k))
    try:
        sd=ck.get('state_dict',ck)
        print('n params tensors:',len(sd))
    except Exception as e: print('sd err',e)
