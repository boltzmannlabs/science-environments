import json, csv, os
RESROOT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_002_pdl1_epitope_targeted_scfv_design"
B = "/home/boltzmann10/.sci/cache/scratch"
analysis = json.load(open(f"{B}/boltz2_task002/analysis.json"))
cands = {r["id"]: r for r in json.load(open(f"{B}/rfantibody_candidates.json"))}
props = {}
with open(f"{B}/antibody_pred_output.csv") as f:
    for row in csv.DictReader(f):
        sid = row["seq_id"]
        props[sid] = {"thermal_stab_protbert": float(row["Thermal_stab_protbert"].strip("[]")),
            "thermal_stab_esm": float(row["Thermal_stab_esm"]), "solubility": row["solubility"],
            "hcdr1": row["H_CDR1"], "hcdr2": row["H_CDR2"], "hcdr3": row["H_CDR3"],
            "lcdr1": row["L_CDR1"], "lcdr2": row["L_CDR2"], "lcdr3": row["L_CDR3"]}
short = ["rf1_d5","rf1_d2","rf1_d3","rf0_d5","rf0_d0"]
for cid,r in analysis.items():
    hotcov=len(r["hotspot_residues_touched"])
    r["score"]=round(r["ipTM"]+hotcov*0.08-r["ipDE"]*0.03-r["clashes"]*0.01,3)
order=sorted(analysis.items(), key=lambda x:-x[1]["score"])
reasons={"rf1_d5":"Best composite: ipTM 0.772, all 5 hotspots, ipDE 3.06, strong thermal stability",
 "rf1_d2":"ipTM 0.714, all 5 hotspots, low clashes (3), high thermal stability",
 "rf1_d3":"ipTM 0.68, all 5 hotspots, fewest clashes (2), highest ESM thermal stability (91.9)",
 "rf0_d5":"ipTM 0.551, all 5 hotspots, conservative VL redesign",
 "rf0_d0":"High ipTM (0.813) but NO hotspot engagement - off-epitope mode (contrast)",
 "rf0_d7":"All 5 hotspots but low interface confidence (ipTM 0.425, ipDE 7.43)",
 "rf1_d9":"All 5 hotspots but lowest ipTM (0.41), high ipDE (8.35)",
 "rf0_d2":"All 5 hotspots but low ipTM (0.402), high ipDE (7.88)",
 "rf0_d8":"All 5 hotspots but low ipTM (0.414), high ipDE (7.61), most clashes (6)",
 "rf1_d6":"High-ish ipTM (0.562) but NO hotspot engagement - off-epitope mode"}
with open(f"{RESROOT}/candidates.csv","w",newline="") as f:
    w=csv.writer(f)
    w.writerow(["candidate_id","workflow","scfv_length","boltz2_pTM","boltz2_ipTM","boltz2_pLDDT","boltz2_iPLDDT","boltz2_ipDE","contact_residues","hotspot_residues_touched","hotspot_contact_pairs","min_contact_A","clashes_lt2.4A","thermal_stab_protbert","thermal_stab_esm","solubility_esm","shortlisted","selection_reason"])
    for cid,r in order:
        p=props.get(cid,{})
        w.writerow([cid,"RF-Antibody (rfdiffusion_proteinmpnn)",cands[cid]["scfv_len"],
            r["pTM"],r["ipTM"],r["pLDDT"],r["iPLDDT"],r["ipDE"],r["n_contact_res"],
            ",".join(map(str,r["hotspot_residues_touched"])),r["hotspot_contact_pairs"],r["min_dist"],r["clashes"],
            p.get("thermal_stab_protbert",""),p.get("thermal_stab_esm",""),p.get("solubility",""),
            "yes" if cid in short else "no",reasons.get(cid,"")])
with open(f"{RESROOT}/sequences.fasta","w") as f:
    for cid in short: f.write(f">{cid} scFv (VH-linker-VL) RF-Antibody design vs PD-L1 V-like\n{cands[cid]['scfv']}\n")
metrics={"shortlist":short,"analysis":analysis,"properties":props,"sequences":{cid:cands[cid] for cid in cands}}
json.dump(metrics, open(f"{RESROOT}/evidence/metrics_new.json","w"), indent=1)
print("wrote candidates.csv, sequences.fasta, metrics_new.json")
print("ranking:", [(c,r['score']) for c,r in order])
