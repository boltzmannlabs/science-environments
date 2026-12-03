import csv

def aar(pred, nat):
    if len(pred) != len(nat):
        return 0.0  # length mismatch = no recovery (IgDesign convention)
    return sum(a==b for a,b in zip(pred,nat))/len(nat)

with open('/home/boltzmann10/.sci/cache/scratch/Eculizumab-C5.csv') as f:
    rows = list(csv.DictReader(f))

native_h1, native_h2, native_h3 = 'GYIFSNYW', 'ILPGSGST', 'ARYFFGSSPNWYFDV'
# split by scope
h3_only = [r for r in rows if r['Method']!='Positive Control' and r['HCDRs Designed']=='HCDR3']
h123 = [r for r in rows if r['Method']!='Positive Control' and r['HCDRs Designed']=='HCDR123']
print(f"HCDR3-only designed rows: {len(h3_only)}, HCDR123 designed rows: {len(h123)}")

# Per-method breakdown
from collections import defaultdict
by_method_h3 = defaultdict(list)
for r in h3_only:
    by_method_h3[r['Method']].append(aar(r['HCDR3'], native_h3))
by_method_123 = defaultdict(list)
for r in h123:
    by_method_123[r['Method']].append(aar(r['HCDR3'], native_h3))

print("\n=== HCDR3-only scope: mean HCDR3 AAR by method ===")
for m, vals in by_method_h3.items():
    print(f"  {m}: n={len(vals)}, mean={sum(vals)/len(vals):.4f}")
print("\n=== HCDR123 scope: mean HCDR3 AAR by method ===")
for m, vals in by_method_123.items():
    print(f"  {m}: n={len(vals)}, mean={sum(vals)/len(vals):.4f}")

# The 'Inverse Folding' rows are the IgDesign reconstruction benchmark (native reconstruction)
# 1-shot AAR = AAR of the single generated sample. The CSV 'Inverse Folding' rows each have one sample.
# The 1-shot aggregate is the mean over samples (one per reference case = here one case, many samples)
# Best-of-100 = max AAR over up to 100 samples
inv_h3 = [r for r in h3_only if r['Method']=='Inverse Folding']
inv_123 = [r for r in h123 if r['Method']=='Inverse Folding']
print(f"\nInverse Folding HCDR3-only: {len(inv_h3)} samples")
print(f"Inverse Folding HCDR123: {len(inv_123)} samples")
if inv_h3:
    vals = [aar(r['HCDR3'], native_h3) for r in inv_h3]
    print(f"  1-shot AAR (mean) = {sum(vals)/len(vals):.4f}")
    print(f"  best-of-{len(vals)} AAR (max) = {max(vals):.4f}")
if inv_123:
    vals = [aar(r['HCDR3'], native_h3) for r in inv_123]
    print(f"  1-shot AAR (mean) = {sum(vals)/len(vals):.4f}")
    print(f"  best-of-{len(vals)} AAR (max) = {max(vals):.4f}")
