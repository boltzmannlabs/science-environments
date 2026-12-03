import torch
ckpt = torch.load('ckpts/igdesign_acvr2b_holdout.ckpt', map_location='cuda:0')
sd = ckpt['state_dict']
v = sd['model.structural_adapter.attention.out_proj.weight']
print('dtype:', v.dtype)
print('element_size:', v.element_size())
print('numel:', v.numel())
print('storage nbytes:', v.untyped_storage().nbytes())
print('shape:', v.shape)
# check the pickle metadata via checkpoint
print('checkpoint keys:', list(ckpt.keys()))
hp = ckpt['hyper_parameters']
print('hp keys:', list(hp.keys()))
