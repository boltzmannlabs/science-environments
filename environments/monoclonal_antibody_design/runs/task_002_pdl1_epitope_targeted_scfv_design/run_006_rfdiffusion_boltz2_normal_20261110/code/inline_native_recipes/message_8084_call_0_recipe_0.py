import json, csv, os, shutil
from collections import OrderedDict
RESROOT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_002_pdl1_epitope_targeted_scfv_design"
B = "/home/boltzmann10/.sci/cache/scratch"
# load data
analysis = json.load(open(f"{B}/boltz2_task002/analysis.json"))
cands = {r["id"]: r for r in json.load(open(f"{B}/rfantibody_candidates.json"))}
# parse property csv
props = {}
with open(f"{B}/antibody_pred_output.csv") as f:
    for row in csv.DictReader(f):
        sid = row["seq_id"]
        props[sid] = {
            "thermal_stab_protbert": float(row["Thermal_stab_protbert"].strip("[]")),
            "thermal_stab_esm": row["Thermal_stab_esm"],
            "solubility": row["solubility"],
            "hcdr1": row["H_CDR1"], "hcdr2": row["H_CDR2"], "hcdr3": row["H_CDR3"],
            "lcdr1": row["L_CDR1"], "lcdr2": row["L_CDR2"], "lcdr3": row["L_CDR3"],
        }
# create dirs
for d in ["structures","evidence"]:
    os.makedirs(f"{RESROOT}/{d}", exist_ok=True)
# shortlist
short = ["rf1_d5","rf1_d2","rf1_d3","rf0_d5","rf0_d0"]
# copy structures for shortlist (cif)
for cid in short:
    src = analysis[cid]["cif"]
    dst = f"{RESROOT}/structures/{cid}_scfv_pdl1_model_0.cif"
    shutil.copy(src, dst)
print("copied structures:", short)
# write sequences.fasta (shortlist)
with open(f"{RESROOT}/sequences.fasta","w") as f:
    for cid in short:
        f.write(f">{cid} scFv (VH-linker-VL) RF-Antibody design vs PD-L1 V-like\n{cands[cid]['scfv']}\n")
# write candidates.csv (all 10 with metrics; shortlist flagged)
with open(f"{RESROOT}/candidates.csv","w",newline="") as f:
    w=csv.writer(f)
    w.writerow(["candidate_id","workflow","scfv_length","boltz2_pTM","boltz2_ipTM","boltz2_pLDDT","boltz2_iPLDDT","boltz2_ipDE","contact_residues","hotspot_residues_touched","hotspot_contact_pairs","min_contact_A","clashes_lt2.4A","thermal_stab_protbert","thermal_stab_esm","solubility_esm","shortlisted","selection_reason"])
    for cid,r in sorted(analysis.items(), key=lambda x:-x[1]["score"]):
        p = props.get(cid,{})
        is_short = cid in short
        reason = ""
        if cid=="rf1_d5": reason="Best composite: high ipTM (0.772), all 5 hotspots engaged, low ipDE (3.06), top thermal stability ESM"
        elif cid=="rf1_d2": reason="Strong: ipTM 0.714, all 5 hotspots, low clashes (3), high thermal stability"
        elif cid=="rf1_d3": reason="Strong: ipTM 0.68, all 5 hotspots, lowest clashes (2), highest thermal stability ESM (91.9)"
        elif cid=="rf0_d5": reason="Moderate: ipTM 0.551, all 5 hotspots, conservative VL redesign"
        elif cid=="rf0_d0": reason="High ipTM (0.813) but NO hotspot engagement - off-epitope binding mode (reported for contrast)"
        w.writerow([cid,"RF-Antibody (rfdiffusion_proteinmpnn)",cands[cid]["scfv_len"],
            r["pTM"],r["ipTM"],r["pLDDT"],r["iPLDDT"],r["ipDE"],r["n_contact_res"],
            ",".join(map(str,r["hotspot_residues_touched"])),r["hotspot_contact_pairs"],r["min_dist"],r["clashes"],
            p.get("thermal_stab_protbert",""),p.get("thermal_stab_esm",""),p.get("solubility",""),
            "yes" if is_short else "no",reason])
print("wrote candidates.csv")
# save metrics.json
metrics = {"shortlist":short,"analysis":analysis,"properties":props,"sequences":{cid:cands[cid] for cid in short}}
json.dump(metrics, open(f"{RESROOT}/evidence/metrics_new.json","w"), indent=1)
print("wrote metrics_new.json")
print("DONE assembly")
