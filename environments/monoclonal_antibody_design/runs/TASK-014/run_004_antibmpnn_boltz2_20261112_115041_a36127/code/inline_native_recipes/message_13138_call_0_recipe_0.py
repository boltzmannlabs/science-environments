import csv
with open("inputs/Osocimab-FXI.csv") as f:
    rows = list(csv.DictReader(f))
pc = [r for r in rows if r["Method"]=="Positive Control"][0]
keys = ["HCDR1 scRMSD (ABB2)","HCDR2 scRMSD (ABB2)","HCDR3 scRMSD (ABB2)","HCDR123 scRMSD (ABB2)","Fv scRMSD (ABB2)",
        "HCDR1 scRMSD (Mean Ensemble)","HCDR2 scRMSD (Mean Ensemble)","HCDR3 scRMSD (Mean Ensemble)","HCDR123 scRMSD (Mean Ensemble)","Fv scRMSD (Mean Ensemble)"]
for k in keys:
    print(k, "=", pc[k])
