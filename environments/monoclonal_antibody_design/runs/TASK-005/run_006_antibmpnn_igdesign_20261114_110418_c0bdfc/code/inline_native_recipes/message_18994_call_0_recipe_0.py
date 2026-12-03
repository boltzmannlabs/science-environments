import glob, json, csv
B="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_results"
RSLT="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_results"
per={}
for f in glob.glob(f"{B}/gal3bp_w3_candidate_eval/outputs_G3BPD-17/extracted/**/*scores_rank_0*.json", recursive=True):
    d=json.load(open(f)); per[f.split('scores_rank_')[1][:3]]=d.get("iptm",0)
print("G3BPD-17 all ranks:", {k:round(v,2) for k,v in sorted(per.items())})
# update metrics.csv row
rows=list(csv.reader(open(f"{RSLT}/metrics.csv")))
for r in rows:
    if r and r[0]=="G3BPD-17":
        r[3]=";".join(str(round(per[k],2)) for k in sorted(per))
with open(f"{RSLT}/metrics.csv","w",newline="") as f:
    csv.writer(f).writerows(rows)
print("metrics.csv updated")
# also fix report.md table cell
rep=open(f"{RSLT}/report.md").read()
rep=rep.replace("0.56; (ranks 2-5 not extracted)", ";".join(str(round(per[k],2)) for k in sorted(per)))
rep=rep.replace("- G3BPD-17 ranks 2-5 scores present in raw zip but not yet tabulated.\n","")
open(f"{RSLT}/report.md","w").write(rep)
print("report.md updated")