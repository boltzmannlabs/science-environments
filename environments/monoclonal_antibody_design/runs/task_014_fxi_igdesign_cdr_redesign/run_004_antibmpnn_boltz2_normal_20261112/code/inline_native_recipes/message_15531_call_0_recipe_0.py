import json
S = "/home/boltzmann10/Naga_jyothi/antibody_benchmarks_agent_scientist/science-environments/environments/antibody_design/config"
ds = json.load(open(f"{S}/shared/definitions.schema.json"))
defs = ds["$defs"]
# region annotations + targetConstruct required sub-shapes (chain_ids, residue_mapping, ptm)
ra = defs["referenceAntibody"]["properties"]["region_annotations"]
print("region_annotations:", json.dumps(ra, indent=None)[:400])
tc = defs["targetConstruct"]
for k in ("chain_ids", "residue_mapping", "post_translational_modifications"):
    print(f"\ntargetConstruct.{k}:", json.dumps(tc["properties"][k], indent=None)[:400])