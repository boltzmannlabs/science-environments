import csv, json, hashlib
from collections import Counter

base = '/home/boltzmann10/.sci/workspace/outputs'
REF_VH = "QVQLVQSGAEVKKPGASVKVSCKASGYIFSNYWIQWVRQAPGQGLEWMGEILPGSGSTEYTENFKDRVTMTRDTSTSTVYMELSSLRSEDTAVYYCARYFFGSSPNWYFDVWGQGTLVTVSS"
REF_VL = "DIQMTQSPSSLSASVGDRVTITCGASENIYGALNWYQQKPGKAPKLLIYGATNLADGVPSRFSGSGSGTDFTLTISSLQPEDFATYYCQNVLNTPLTFGQGTKVEIK"
NAT = {'H1':'GYIFSNYW','H2':'ILPGSGST','H3':'ARYFFGSSPNWYFDV'}
POS = {'H1':(26,33),'H2':(51,58),'H3':(97,111)}

def aar(pred, nat):
    return sum(a==b for a,b in zip(pred,nat))/len(nat) if len(pred)==len(nat) else 0.0

def load_metrics(path):
    with open(path) as f:
        return list(csv.DictReader(f))

def load_seqs(path):
    with open(path) as f:
        return list(csv.DictReader(f))

def cdr(vh, s, e): return vh[s-1:e]

def process(scope, seq_path, metrics_path, mask):
    seqs = load_seqs(seq_path)
    mets = load_metrics(metrics_path)
    out = []
    for i, r in enumerate(seqs):
        vh = r['heavy_chain']
        m = mets[i] if i < len(mets) else {}
        c1, c2, c3 = (cdr(vh, *POS['H1']), cdr(vh, *POS['H2']), cdr(vh, *POS['H3']))
        rec = {
            'scope': scope,
            'sample': i+1,
            'vh': vh, 'vl': r['light_chain'],
            'hcdr1': c1, 'hcdr2': c2, 'hcdr3': c3,
            'aar_h1': aar(c1, NAT['H1']), 'aar_h2': aar(c2, NAT['H2']), 'aar_h3': aar(c3, NAT['H3']),
            'bmpnn_score': float(m.get('score', 0) or 0),
            'seq_recovery': float(m.get('seq_recovery', 0) or 0),
            'vh_sha8': hashlib.sha256(vh.encode()).hexdigest()[:8],
        }
        out.append(rec)
    return out

h3 = process('HCDR3_only', f'{base}/_hcdr3/antibmpnn_results.csv', f'{base}/_hcdr3/antibmpnn_generation_metrics.csv', (97,111))
h123 = process('HCDR123', f'{base}/_hcd123/antibmpnn_results.csv', f'{base}/_hcd123/antibmpnn_generation_metrics.csv', (26,33))

allc = h3 + h123
print(f"Total candidates: {len(allc)}")

# aggregates: 1-shot (mean over all) and best-of-100 (max) per scope/CDR
for scope, rows in [('HCDR3_only', h3), ('HCDR123', h123)]:
    print(f"\n--- {scope} (n={len(rows)}) ---")
    for k in ('aar_h1','aar_h2','aar_h3'):
        vals = [r[k] for r in rows]
        print(f"  {k}: 1-shot(mean)={sum(vals)/len(vals):.4f}  best-of-100(max)={max(vals):.4f}")

# dedupe
seen, uniq = set(), []
for r in allc:
    key = r['vh']
    if key not in seen:
        seen.add(key); uniq.append(r)
print(f"\nUnique VH sequences: {len(uniq)} ({len(h3)} HCDR3-only -> {len({r['vh'] for r in h3})} uniq; {len(h123)} HCDR123 -> {len({r['vh'] for r in h123})} uniq)")

# native recovery check: any exact native CDR3?
exact_h3 = [r for r in h3 if r['hcdr3'] == NAT['H3']]
exact_h123 = [r for r in h123 if r['hcdr3'] == NAT['H3']]
print(f"Exact native HCDR3 recovered: HCDR3-only={len(exact_h3)}, HCDR123={len(exact_h123)}")

# top by AAR H3 then bmpnn score
h3_sorted = sorted(h3, key=lambda r: (-r['aar_h3'], -r['bmpnn_score']))
h123_sorted = sorted(h123, key=lambda r: (-(r['aar_h1']+r['aar_h2']+r['aar_h3']), -r['bmpnn_score']))
print("\nTop 5 HCDR3-only by AAR_H3:")
for r in h3_sorted[:5]:
    print(f"  s{r['sample']:03d} aar_h3={r['aar_h3']:.3f} score={r['bmpnn_score']:.3f} H3={r['hcdr3']}")
print("Top 5 HCDR123 by summed AAR:")
for r in h123_sorted[:5]:
    print(f"  s{r['sample']:03d} aar=({r['aar_h1']:.2f},{r['aar_h2']:.2f},{r['aar_h3']:.2f}) score={r['bmpnn_score']:.3f}")

# save working set
json.dump({'h3': h3, 'h123': h123}, open(f'{base}/candidates_processed.json','w'), indent=1)
print(f"\nSaved {base}/candidates_processed.json")
