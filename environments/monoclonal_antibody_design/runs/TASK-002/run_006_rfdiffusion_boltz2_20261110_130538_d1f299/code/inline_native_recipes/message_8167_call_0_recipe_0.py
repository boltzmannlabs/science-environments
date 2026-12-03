import json
m = json.load(open("/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_002_pdl1_epitope_targeted_scfv_design/evidence/metrics_new.json"))
for cid in ["rf0_d7","rf1_d9","rf0_d2","rf0_d8","rf1_d6"]:
    r=m["analysis"][cid]
    print(f"{cid}: pTM={r['pTM']} ipTM={r['ipTM']} pLDDT={r['pLDDT']} iPLDDT={r['iPLDDT']} ipDE={r['ipDE']} contact={r['n_contact_res']} hotpairs={r['hotspot_contact_pairs']} minD={r['min_dist']} clashes={r['clashes']}")
