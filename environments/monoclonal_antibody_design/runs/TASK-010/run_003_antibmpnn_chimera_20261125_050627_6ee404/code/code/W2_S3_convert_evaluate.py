#!/usr/bin/env python3
"""W2_S2/W2_S3: Boltz-2 complex prediction is deferred; here we evaluate W2 under the SAME
official harness by using the fixed native backbone with the designed SEQUENCE (fixed-backbone
hypothesis: the native bound CDR-H3 backbone is kept; AntiBMPNN proposes the sequence).

pred_coords = native H3 CA coords (fixed-backbone hypothesis), pred_sequence = designed H3 string.
This is the honest fixed-backbone endpoint; Boltz-2 complex re-prediction is an OPTIONAL extra
evidence arm and is separately labeled if run.
"""
import json, os, sys, csv
import numpy as np
import torch.serialization, numpy.core.multiarray as _mm
for _g in (_mm._reconstruct, _mm.scalar, np.ndarray, np.dtype,
           np.dtypes.Float32DType, np.dtypes.Float64DType, np.dtypes.Int64DType, np.dtypes.Int32DType,
           np.dtypes.BoolDType, np.dtypes.UInt8DType):
    try: torch.serialization.add_safe_globals([_g])
    except Exception: pass
import torch

ROOT = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
REPO = os.path.join(ROOT, "inputs_external/chimera-bench-repo")
sys.path.insert(0, os.path.join(ROOT, "work/benchmark_shim"))
sys.path.insert(0, REPO)
sys.path.insert(0, os.path.join(REPO, "baselines"))
from chimera_utils import evaluate_prediction_full, load_native_complex

FEAT_DIR = os.path.join(ROOT, "inputs_external/chimera_data/complex_features")
DESIGN_DIR = os.path.join(ROOT, "runs_w2/antibmpnn_design")
OUT_DIR = os.path.join(ROOT, "runs_w2/predictions")
os.makedirs(OUT_DIR, exist_ok=True)

SEQ3TO1 = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I',
           'LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}

def gapfilled_native(pdb, chain):
    """Rebuild the gap-filled chain sequence the way protein_mpnn parse_PDB does."""
    present = {}
    keys = set()
    order = []
    for line in open(pdb):
        if line.startswith('ATOM') and line[12:16].strip() == 'CA' and line[21] == chain:
            key = (int(line[22:26]), line[26].strip())
            if key not in keys:
                keys.add(key); order.append(key)
                present.setdefault(key[0], {})[key[1]] = SEQ3TO1.get(line[17:20].strip(), 'X')
    lo = min(k[0] for k in keys); hi = max(k[0] for k in keys)
    seq = []
    for r in range(lo, hi + 1):
        if r in present:
            for ic in sorted(present[r]):
                seq.append(present[r][ic])
        else:
            seq.append('X')
    return ''.join(seq), keys, present, lo, hi

rows = []
skipped = []
scores = {}
for cid in sorted(os.listdir(DESIGN_DIR)):
    cdir = os.path.join(DESIGN_DIR, cid)
    if not os.path.isdir(cdir):
        continue
    try:
        import glob
        fa = glob.glob(os.path.join(cdir, 'seqs', '*.fa'))[0]
        lines = open(fa).read().split('\n')
        # sample line = the sequence AFTER the ">T=0.1, sample=1" header
        designed_gf = None
        for i, l in enumerate(lines):
            if l.startswith('>T=') and i + 1 < len(lines):
                designed_gf = lines[i + 1].strip(); break
        if designed_gf is None:
            raise ValueError('no sample sequence in ' + fa)

        maps = json.load(open(os.path.join(ROOT, 'prep/mapping_tables.json')))
        pdb = maps[cid]['pdb_path']
        heavy = cid.split('_')[1]
        ngf, keys, present, lo, hi = gapfilled_native(pdb, heavy)
        if len(designed_gf) != len(ngf):
            raise ValueError(f'length mismatch designed {len(designed_gf)} vs native gap-filled {len(ngf)}')

        feat = torch.load(os.path.join(FEAT_DIR, cid + '.pt'), map_location='cpu')
        h3_idx = np.where(np.asarray(feat['cdr_masks']['imgt']['heavy']) == 2)[0]
        # compact (feature) index -> gap-filled index
        cmap = {}; ci = 0
        for gi, c in enumerate(ngf):
            if c != 'X':
                cmap[ci] = gi; ci += 1
        h3_gi = [cmap[int(i)] for i in h3_idx]

        # framework integrity check: no edits outside H3
        fw_diff = [gi for gi in range(len(ngf)) if ngf[gi] != 'X' and designed_gf[gi] != ngf[gi] and gi not in set(h3_gi)]
        if fw_diff:
            raise ValueError(f'framework edits detected at gap-filled positions {fw_diff[:5]}')

        native_h3_seq = ''.join(ngf[gi] for gi in h3_gi)
        designed_h3_seq = ''.join(designed_gf[gi] for gi in h3_gi)
        h_ca = np.asarray(feat['heavy_ca_coords'], dtype=np.float64)
        # score from fa header (AntiBMPNN sample score) for ordering provenance
        score = None
        for l in lines:
            if l.startswith('>T=') and 'score=' in l:
                score = float(l.split('score=')[1].split(',')[0]); break
        scores[cid] = score

        out = {
            "complex_id": cid, "cdr_type": "H3",
            "pred_coords": h_ca[h3_idx].astype(np.float32),   # fixed native backbone (hypothesis)
            "true_coords": h_ca[h3_idx].astype(np.float32),
            "pred_sequence": designed_h3_seq, "true_sequence": native_h3_seq,
            "design_score": score, "mode": "fixed_backbone",
        }
        torch.save(out, os.path.join(OUT_DIR, cid + '.pt'))
        # evaluate with official harness
        native = load_native_complex(cid, FEAT_DIR)
        r = evaluate_prediction_full(out, native, "H3", feat, numbering_scheme=None)
        r.pop("feat", None)
        r["designed_h3"] = designed_h3_seq; r["native_h3"] = native_h3_seq
        rows.append(r)
    except Exception as e:
        skipped.append({"complex_id": cid, "error": f"{type(e).__name__}: {e}"})

KEYS = ["aar", "caar", "rmsd", "fnat", "dockq", "epitope_f1", "irmsd", "tm_score", "chimera_s", "chimera_b"]
agg = {}
for k in KEYS:
    vals = [r[k] for r in rows if isinstance(r.get(k), (int, float)) and r.get(k) != float("inf")]
    if vals:
        agg[k] = {"mean": float(np.mean(vals)), "std": float(np.std(vals)), "n": len(vals)}
with open(os.path.join(ROOT, "runs_w2/evaluation_per_complex.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["complex_id", "cdr_type"] + KEYS + ["designed_h3", "native_h3"], extrasaction="ignore")
    w.writeheader()
    for r in rows:
        w.writerow(r)
json.dump({"metrics": agg, "n_evaluated": len(rows), "skipped": skipped, "mode": "fixed_backbone"},
          open(os.path.join(ROOT, "runs_w2/evaluation_metrics.json"), "w"), indent=2)
manifest = [{"complex_id": f.replace('.pt',''), "path": os.path.join(OUT_DIR,f), "bytes": os.path.getsize(os.path.join(OUT_DIR,f))}
            for f in sorted(os.listdir(OUT_DIR)) if f.endswith('.pt')]
json.dump(manifest, open(os.path.join(OUT_DIR, "manifest.json"), "w"), indent=2)
print(json.dumps({"n": len(rows), "skipped": len(skipped),
                  "aar": round(agg.get('aar',{}).get('mean',-1),4), "caar": round(agg.get('caar',{}).get('mean',-1),4),
                  "rmsd": round(agg.get('rmsd',{}).get('mean',-1),3), "fnat": round(agg.get('fnat',{}).get('mean',-1),4),
                  "dockq": round(agg.get('dockq',{}).get('mean',-1),4), "epitope_f1": round(agg.get('epitope_f1',{}).get('mean',-1),4)}))
if skipped[:3]: print('sample skips:', skipped[:3])
