#!/usr/bin/env python3
"""Node 2 bundle assembly part 1: designed_sequences.fasta, shortlist.csv, benchmark_comparison.csv.
All values from on-disk artifacts or W1.5 computation (w15_results.json). No new science."""
import json, csv, os, hashlib

T = "/home/boltzmann10/MONOCLONAL_SUBAGENT/task_002_pdl1_epitope_targeted_scfv_design"
R = f"{T}/pdl1_results"
os.makedirs(R, exist_ok=True)

def sha256(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()

SCREENED = {'cand_002','cand_021','cand_034','cand_038','cand_050','cand_053','cand_061','cand_073'}
w15 = json.load(open(f"{R}/w15_results.json"))
scr = json.load(open(f"{T}/evaluation/screening_results.json"))
run = json.load(open(f"{T}/evaluation/boltz2/run_status.json"))
secs = {r['candidate_id']: r['seconds'] for r in run['results']}

# ---------------- 1. designed_sequences.fasta ----------------
seqs, name, buf = [], None, []
for l in open(f"{T}/generation/candidates.fasta"):
    if l.startswith('>'):
        if name: seqs.append((name, ''.join(buf)))
        name, buf = l[1:].strip(), []
    else:
        buf.append(l.strip())
seqs.append((name, ''.join(buf)))
assert len(seqs) == 75 and all(len(s) == 242 for _, s in seqs), (len(seqs), set(len(s) for _, s in seqs))

CDR_HDR = "CDRs=H1:26-33,H2:51-58,H3:97-109,L1:162-167,L2:185-190,L3:224-232"
with open(f"{R}/designed_sequences.fasta", "w") as f:
    for cid, s in seqs:
        assert cid in {f"cand_{i:03d}" for i in range(1, 76)}
        f.write(f">{cid} VH=1-120 linker=121-135(AGGGGSGGGGSGGGS) VL=136-242 {CDR_HDR} "
                f"screened={'yes' if cid in SCREENED else 'no'}\n{s}\n")

# ---------------- 2. shortlist.csv ----------------
COMMON_NOTES = ("crude geometric metrics (hbonds no angle filter; clashes no bonded-neighbor exclusion); "
                "single predictor Boltz2 2.2.1 seed 37 single sample; antigen is Germinal PREDICTED model not experimental coordinates; "
                "no experimental validation")
rows = []
for c in scr['results']:
    cid = c['candidate_id']
    w = w15['candidates'][cid]
    elig = c['n_hotspots_contacted'] >= 4 and c['iptm'] >= 0.70
    fail = []
    if c['n_hotspots_contacted'] < 4: fail.append(f"n_hotspots={c['n_hotspots_contacted']}<4")
    if c['iptm'] < 0.70: fail.append(f"iptm={c['iptm']}<0.70")
    notes = COMMON_NOTES
    if cid == 'cand_038':
        notes += "; FLAG: 7 crude clashes <2.4 A (no bonded-neighbor exclusion; may include bonded pairs)"
    if not elig:
        notes += f"; INELIGIBLE: {' AND '.join(fail)}"
    if cid == 'cand_073':
        notes += "; IS=0 reflects off-epitope drift (0 hotspots contacted), not favorable novelty"
    rows.append({
        "candidate_id": cid, "eligible": "yes" if elig else "no",
        "iptm": c['iptm'], "complex_plddt": c['complex_plddt'],
        "ab_iptm": c['ab_iptm'], "ac_iptm": c['ac_iptm'],
        "n_hotspots": c['n_hotspots_contacted'],
        "hotspots": "/".join(str(h) for h in c['hotspots_contacted']) if c['hotspots_contacted'] else "",
        "n_cdr_residues": c['n_cdr_residues'],
        "cdrs": "+".join(c['cdr_contributions'].keys()) if c['cdr_contributions'] else "",
        "hbonds_crude": c['interface_hbonds_crude'], "clashes_lt2p4": c['interface_clashes_lt2p4'],
        "cdr_identity_vs_h5_pct": w['cdr_identity_concat_vs_h5_pct'],
        "is_metric_antigen_jaccard": w['is_metric_antigen_jaccard'],
        "liabilities": "; ".join(w['liabilities']),
        "uncertainty_notes": notes,
    })
rows.sort(key=lambda r: (-r['iptm']))
rank = 0
for r in rows:
    if r['eligible'] == 'yes':
        rank += 1
        r['rank'] = rank
    else:
        r['rank'] = ''
cols = ["rank","candidate_id","eligible","iptm","complex_plddt","ab_iptm","ac_iptm","n_hotspots",
        "hotspots","n_cdr_residues","cdrs","hbonds_crude","clashes_lt2p4","cdr_identity_vs_h5_pct",
        "is_metric_antigen_jaccard","liabilities","uncertainty_notes"]
with open(f"{R}/shortlist.csv", "w", newline='') as f:
    wtr = csv.DictWriter(f, fieldnames=cols)
    wtr.writeheader()
    for r in rows:
        wtr.writerow(r)

# ---------------- 3. benchmark_comparison.csv ----------------
bm = [
 ["H5 global CA RMSD (A)", "1.25", "H5 predicted-vs-experimental global C-alpha RMSD, Germinal paper predictor (H5 reconstruction)",
  "14.942", "Boltz2 2.2.1 local prediction of H5+PD-L1; Kabsch on PD-L1 CA; position-matched CA RMSD (prior executed evidence /home/boltzmann10/shared_metric_tools/results/task002_h5_rmsd.json)",
  "different predictors; limited comparability; executed value is not a reproduction of the published number"],
 ["designs passing computational filters", "470", "Germinal paper AF3-calibrated computational filters (their pipeline/population)",
  "8 screened / 5 eligible", "this run: AntiBMPNN 75 generated, 8 Boltz2-screened, frozen rule n_hotspots>=4 AND iptm>=0.70",
  "different filter definitions and populations; counts not comparable"],
 ["experimentally validated binders", "48", "Germinal paper experimental validation",
  "0", "computational only; no binding/affinity/experimental work performed in this run",
  "no experimental work performed; not comparable"],
 ["CDR identity (%)", "~40 typical / <52 cap", "vs known-antibody-sequence database (paper comparator), PD-L1/IL3 context",
  "30.8-31.4 (concatenated CDR, per-candidate in shortlist.csv)", "identity vs H5 scFv ONLY (NW match+1/mismatch-1/gap-1; matches/alignment length)",
  "comparator scope differs: H5 single comparator here vs known-sequence DB in paper; values not comparable"],
 ["IS (interface similarity)", "<= 0.2", "paper definition (their interface-similarity metric)",
  "0.4000-0.7407 eligible set; 0.0 cand_073 (off-epitope)", "OUR frozen definition: antigen-side interface residue Jaccard vs 35TL (|I_cand n I_35TL| / |I_cand u I_35TL|, any atom <=5.0 A)",
  "our definition, scope differs from paper's IS; not comparable to the <=0.2 threshold"],
]
with open(f"{R}/benchmark_comparison.csv", "w", newline='') as f:
    wtr = csv.writer(f)
    wtr.writerow(["metric","published_value","published_scope","executed_value","executed_scope","comparability_note"])
    wtr.writerows(bm)

n_elig = sum(1 for r in rows if r['eligible'] == 'yes')
print(f"files 1-3 written; eligible={n_elig}")
for r in rows:
    print(r['rank'], r['candidate_id'], r['eligible'], r['iptm'], r['cdr_identity_vs_h5_pct'], r['is_metric_antigen_jaccard'])
