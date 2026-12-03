import torch, esm
m=esm.pretrained.esmfold_v1().eval().cuda()
with torch.no_grad():
    o=m.infer(["QVQLVQSGAEVKKPGASVKVSCKASGYIFSNYW"])
print("type",type(o))
if isinstance(o,dict):
    print("keys",list(o.keys()))
    for k,v in o.items():
        print(k,type(v), (len(v) if hasattr(v,'__len__') else ''))
else:
    print("str head", str(o)[:500])
