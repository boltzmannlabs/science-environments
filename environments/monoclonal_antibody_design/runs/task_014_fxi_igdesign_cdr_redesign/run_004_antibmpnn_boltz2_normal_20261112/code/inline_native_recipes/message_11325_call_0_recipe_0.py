import pandas as pd
df = pd.read_csv("/home/boltzmann10/.sci/cache/scratch/Osocimab-FXI.csv")
print(df.shape)
print("Method values:", df["Method"].value_counts().to_dict())
print("HCDRs Designed values:", df["HCDRs Designed"].value_counts(dropna=False).to_dict())
print("Target values:", df["Target"].value_counts().to_dict())
print("Reference Ab values:", df["Reference Ab"].value_counts().to_dict())
# Show a few rows with key cols
key = ["Target","Reference Ab","Method","HCDRs Designed","HCDR1","HCDR2","HCDR3","KD (nM)","Binding Replicates","Replicates"]
print(df[key].head(8).to_string())
print("...")
print(df[key].tail(8).to_string())
# check nan patterns in scRMSD cols
sc_cols = [c for c in df.columns if "scRMSD" in c and "Ensemble" not in c]
print("\nscRMSD cols:", len(sc_cols))
print("rows with all positive-control scRMSD NaN:", df[sc_cols].isna().all(axis=1).sum())
