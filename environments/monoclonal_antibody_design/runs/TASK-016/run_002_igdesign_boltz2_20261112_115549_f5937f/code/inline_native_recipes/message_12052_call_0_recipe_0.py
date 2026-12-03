import torch
ckpt = torch.load('ckpts/igdesign_acvr2b_holdout.ckpt', map_location='cuda:0')
sd = ckpt['state_dict']
print('GPU allocated GB:', torch.cuda.memory_allocated()/1e9)
print('GPU reserved GB:', torch.cuda.memory_reserved()/1e9)
# verify a tensor value is sane (not garbage)
v = sd['model.structural_adapter.attention.out_proj.weight']
print('out_proj.weight stats:', v.mean().item(), v.std().item(), v.min().item(), v.max().item())
torch.cuda.empty_cache()
