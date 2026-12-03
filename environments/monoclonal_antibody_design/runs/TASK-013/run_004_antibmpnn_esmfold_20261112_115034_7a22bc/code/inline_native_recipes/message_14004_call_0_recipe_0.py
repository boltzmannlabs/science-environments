import csv
from statistics import mean, median

p = '/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_013_c5_igdesign_cdr_redesign/evidence/reference/Eculizumab-C5.csv'
rows = list(csv.DictReader(open(p)))

def f(x):
    try: return float(x)
    except: return None

# Inverse Folding = the computational reconstruction benchmark samples (the published IgDesign metric)
if_rows = [r for r in rows if r['Method']=='Inverse Folding']
h3_rows = [r for r in if_rows if r['HCDRs Designed']=='HCDR3']
h123_rows = [r for r in if_rows if r['HCDRs Designed']=='HCDR123']
print(f"Inverse Folding rows: HCDR3-only n={len(h3_rows)}, HCDR123 n={len(h123_rows)}")

for scope, rr in [('HCDR3-only', h3_rows), ('HCDR123', h123_rows)]:
    print(f"\n=== {scope} (benchmark Inverse-Folding samples) ===")
    for pred in ('ABB2','ABB3','ABB3-LM','ESMFold'):
        for region in ('HCDR3','Fv'):
            col = f"{region} scRMSD ({pred})"
            vals = [f(r[col]) for r in rr if f(r[col]) is not None]
            if vals:
                print(f"  {pred:9s} {region:5s} n={len(vals):3d} mean={mean(vals):.4f} median={median(vals):.4f} min={min(vals):.4f} max={max(vals):.4f}")
    # also HCDR1/HCDR2 for the HCDR123 scope
    if scope == 'HCDR123':
        for pred in ('ESMFold',):
            for region in ('HCDR1','HCDR2'):
                col = f"{region} scRMSD ({pred})"
                vals = [f(r[col]) for r in rr if f(r[col]) is not None]
                if vals:
                    print(f"  {pred:9s} {region:5s} n={len(vals):3d} mean={mean(vals):.4f} median={median(vals):.4f} min={min(vals):.4f} max={max(vals):.4f}")
