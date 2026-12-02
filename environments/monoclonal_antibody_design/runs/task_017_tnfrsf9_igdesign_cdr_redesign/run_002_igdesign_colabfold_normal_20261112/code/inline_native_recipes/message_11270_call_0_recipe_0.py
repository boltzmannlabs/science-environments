import csv

path = "/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/data/Utomilumab-TNFRSF9.csv"
with open(path) as f:
    reader = csv.DictReader(f)
    rows = list(reader)
    print("columns:", reader.fieldnames)
print("n_rows:", len(rows))
for r in rows:
    for k, v in r.items():
        if len(str(v)) > 120:
            print(f"  {k}: {str(v)[:120]}... (len {len(str(v))})")
        else:
            print(f"  {k}: {v}")
