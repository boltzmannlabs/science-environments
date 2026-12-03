import json, glob
paths = glob.glob("/home/boltzmann10/.sci/installs/*/environments/*/workspace/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json")
paths.sort(key=lambda p: __import__("os").path.getmtime(p))
cat = json.load(open(paths[-1]))
print("catalog:", paths[-1], cat.get("schema_version"), cat.get("status"), "tools:", len(cat["tools"]))
for jn in ["Multimer_Structure_Prediction", "Mol_Probity", "Netsolp", "Prodigy", "Boltz2", "AntiBMPNN", "stability-binding-ddg"]:
    t = cat["tools"].get(jn)
    if not t:
        print(jn, "NOT FOUND"); continue
    print("\n=====", jn, "| display:", t.get("display_name"), "| status:", t.get("status"), "| module:", t.get("module_id"))
    print("description:", (t.get("description") or "")[:400])
    rs = t.get("request_schema") or t.get("requestSchema")
    print("request_schema:", json.dumps(rs, indent=None)[:1500])
    for k in ("input_mode","input_modes","file_fields","required","examples","review_notes"):
        if k in t: print(k, ":", json.dumps(t[k])[:800])