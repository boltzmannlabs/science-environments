import json
p="/home/boltzmann10/.sci/installs/2f6cfbb8b5ec21d0/environments/b4d669922af44136b311cf4fe0e34aa7/workspace/plugins/boltzmann/references/tool-contracts.v1.json"
import os
if not os.path.exists(p):
    import glob
    cands=glob.glob("/home/boltzmann10/.sci/installs/**/plugins/boltzmann/references/tool-contracts.v1.json",recursive=True)
    print("candidates",cands[:3]); p=cands[0] if cands else None
d=json.load(open(p))
tools=d.get("tools",{})
for name in ["igdesign","IgDesign","Boltz2","Antibody_Prediction","esmfold","ESMfold"]:
    if name in tools:
        t=tools[name]
        print("="*12,name)
        print("  status",t.get("contract_status"),"module",t.get("module_id"))
        req=t.get("request",{}) or t.get("request_schema",{})
        # print field names
        props=req.get("properties",{}) if isinstance(req,dict) else {}
        print("  fields",list(props.keys())[:30])
        print("  required",req.get("required") if isinstance(req,dict) else None)
print("total tools",len(tools))
# search names containing igdesign
print("igdesign-like:",[k for k in tools if "igdesign" in k.lower()])
