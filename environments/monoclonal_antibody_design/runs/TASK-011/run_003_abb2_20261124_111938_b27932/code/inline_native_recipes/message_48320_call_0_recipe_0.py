import json, subprocess
panel = json.load(open('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/results/raw/boltz2_panel.json'))
payloads = []
for p in panel['panel']:
    payloads.append({
        "member_id": p['id'],
        "job_name": "Boltz2",
        "experiment_data": {
            "Protein_Sequences": [p['vh'], p['vl']],
            "DNA_Sequences": [], "RNA_Sequences": [], "SMILES": []
        },
        "VH": p['vh'], "VL": p['vl'],
        "source": p['source']
    })
json.dump(payloads, open('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/results/raw/boltz2_payloads.json','w'), indent=1)
print("payloads:", len(payloads), [p['member_id'] for p in payloads])