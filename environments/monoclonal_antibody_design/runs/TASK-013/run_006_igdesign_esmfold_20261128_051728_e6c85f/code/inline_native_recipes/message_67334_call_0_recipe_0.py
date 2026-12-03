import torch, esm
print("imports ok", flush=True)
m=esm.pretrained.esmfold_v1().eval().cuda()
print("model loaded", flush=True)
with torch.no_grad():
    o=m.infer(["QVQLVQSGAEVKKPGASVKVSCKASGYIFSNYW"])
p=o["pdbs"][0].splitlines()
print("ATOM lines:",sum(1 for l in p if l.startswith('ATOM')))
for l in p:
    if l.startswith('ATOM') and l[12:16].strip()=='CA':
        print("first CA:",repr(l[:30])); break
print("confidence len:",len(o['confidence'][0]['plddt']))
