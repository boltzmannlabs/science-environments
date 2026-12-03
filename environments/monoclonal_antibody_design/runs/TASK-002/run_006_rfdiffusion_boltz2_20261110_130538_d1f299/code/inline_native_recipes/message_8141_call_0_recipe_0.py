import json
m = json.load(open("/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_002_pdl1_epitope_targeted_scfv_design/evidence/metrics_new.json"))
for cid in m["shortlist"]:
    r=m["analysis"][cid]; p=m["properties"][cid]
    print(f"{cid}: pTM={r['pTM']} ipTM={r['ipTM']} pLDDT={r['pLDDT']} iPLDDT={r['iPLDDT']} ipDE={r['ipDE']} contact={r['n_contact_res']} hot={r['hotspot_residues_touched']} hotpairs={r['hotspot_contact_pairs']} minD={r['min_dist']} clashes={r['clashes']}")
    print(f"   protbert={p['thermal_stab_protbert']} esm={p['thermal_stab_esm']} solub={p['solubility']}")
# all 10 ranking
print("\nAll-10 ranking:")
for cid,r in sorted(m["analysis"].items(), key=lambda x:-x[1]["score"]):
    print(f"  {cid}: score={r['score']} ipTM={r['ipTM']} hot={r['hotspot_residues_touched']} ipDE={r['ipDE']}")
