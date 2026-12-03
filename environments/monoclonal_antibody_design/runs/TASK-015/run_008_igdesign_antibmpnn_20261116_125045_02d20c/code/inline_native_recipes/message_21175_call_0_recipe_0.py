import json
ENV = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
panel = json.load(open(f"{ENV}/src/task_015_il36r_igdesign_cdr_redesign/run_005_boltz2_fv_structural_consistency/inputs/boltz2_panel.json"))
payloads = []
for p in panel:
    payloads.append({
        "member_id": p["member_id"],
        "job_name": "Boltz2",
        "experiment_data": {
            "Protein_Sequences": [p["vh"], p["vl"]],
            "DNA_Sequences": [], "RNA_Sequences": [], "SMILES": []
        },
        "VH": p["vh"], "VL": p["vl"], "source_run": p.get("source_run"),
    })
out = f"{ENV}/src/task_015_il36r_igdesign_cdr_redesign/run_005_boltz2_fv_structural_consistency/inputs/boltz2_payloads.json"
json.dump(payloads, open(out, "w"), indent=1)
print(f"wrote {len(payloads)} payloads")
