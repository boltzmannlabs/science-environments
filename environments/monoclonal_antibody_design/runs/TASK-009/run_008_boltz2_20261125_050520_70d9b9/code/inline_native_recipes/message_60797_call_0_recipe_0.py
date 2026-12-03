import json
p="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_009_trem2_scfv_design/research/tool_catalog.boltzmann.json"
d=json.load(open(p))
print("state",d.get("state"),"source",d.get("source"))
cat=d.get("catalog",{})
print("catalog type",type(cat),"len",len(cat))
tools=cat.get("tools",cat) if isinstance(cat,dict) else cat
if isinstance(tools,dict):
    print("tool names w igdesign/boltz/antibody_pred:",[k for k in tools if any(x in k.lower() for x in ["igdesign","boltz","antibody_pred","esmfold"])])
    for name in ["igdesign","IgDesign","Boltz2","Antibody_Prediction","ESMfold"]:
        if name in tools:
            t=tools[name]; print("="*10,name,"status",t.get("contract_status"))
            print(json.dumps(t,indent=1)[:1400])
