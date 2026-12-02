#!/usr/bin/env python3
"""W1.5 novelty / liability analysis (CPU-only) for task_002 PD-L1 epitope-targeted scFv design.

Reads EXECUTED artifacts read-only (generation/, evaluation/, shared_metric_tools/).
Writes w15_results.json beside this script. No scientific submissions, no GPU.

Methods (frozen in-record):
 (a) H5 CDR extraction: Needleman-Wunsch global alignment (match +1, mismatch -1,
     linear gap -1 - same as preflight_report.json h5_check) of H5 VH (FASTA chain B)
     to parent VH and H5 VL (chain C) to parent VL; parent CDR intervals (1-based,
     framework coordinates) mapped onto H5 through the alignment columns.
     Per-candidate per-CDR identity vs H5 CDR = alignment matches / alignment length.
     Comparator scope: H5 ONLY - NOT the paper's known-antibody-sequence database.
 (b) IS metric (OUR frozen definition, not the paper's): antigen-side interface
     residue Jaccard. I_cand = PD-L1 chain A residues with any atom <= 5.0 A of the
     antibody (chains B+C = VH+VL; input_manifest.json chain_convention: A=target,
     B=VH, C=VL, linker omitted). I_35TL = same for 35TL chains B+C vs A.
     IS = |I_cand ∩ I_35TL| / |I_cand ∪ I_35TL| in common (germinal) numbering.
     35TL chain A (114 res, numbered 2..115) is aligned to the 115-res germinal
     target to establish the numbering map. Lower IS = more interface novelty here.
 (c) Sequence liabilities scanned on CDR regions only (framework inherited from the
     clinical-parent scaffold; framework liabilities were NOT redesigned).
"""
import json, re, os, hashlib
import numpy as np

T = "/home/boltzmann10/MONOCLONAL_SUBAGENT/task_002_pdl1_epitope_targeted_scfv_design"
H5_FASTA = "/home/boltzmann10/shared_metric_tools/prepared/task002_h5_pdl1.fasta"
PDB_35TL = "/home/boltzmann10/shared_metric_tools/prepared/35TL.pdb"
OUT = os.path.dirname(os.path.abspath(__file__))

aa3to1 = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G',
          'HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S',
          'THR':'T','TRP':'W','TYR':'Y','VAL':'V'}

def sha256(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()

# ---------- Needleman-Wunsch (match 1 / mismatch -1 / linear gap -1) ----------
def nw_global(a, b, match=1, mismatch=-1, gap=-1):
    n, m = len(a), len(b)
    D = np.zeros((n + 1, m + 1), dtype=np.int32)
    D[:, 0] = np.arange(n + 1) * gap
    D[0, :] = np.arange(m + 1) * gap
    for i in range(1, n + 1):
        ai = a[i - 1]
        Mi = D[i - 1, :]
        for j in range(1, m + 1):
            diag = Mi[j - 1] + (match if ai == b[j - 1] else mismatch)
            up = D[i - 1, j] + gap
            left = D[i, j - 1] + gap
            D[i, j] = max(diag, up, left)
    i, j, ta, tb = n, m, [], []
    while i > 0 or j > 0:
        if i > 0 and j > 0 and D[i, j] == D[i - 1, j - 1] + (match if a[i - 1] == b[j - 1] else mismatch):
            ta.append(a[i - 1]); tb.append(b[j - 1]); i -= 1; j -= 1
        elif i > 0 and D[i, j] == D[i - 1, j] + gap:
            ta.append(a[i - 1]); tb.append('-'); i -= 1
        else:
            ta.append('-'); tb.append(b[j - 1]); j -= 1
    return ''.join(reversed(ta)), ''.join(reversed(tb))

def identity_pct(a, b):
    aa, bb = nw_global(a, b)
    matches = sum(1 for x, y in zip(aa, bb) if x == y and x != '-')
    L = len(aa)
    return (round(100.0 * matches / L, 1) if L else 0.0), matches, L

def extract_h5_cdr(aln_parent, aln_h5, start, end):
    """H5 residues in alignment columns whose parent residue is parent position start..end (1-based)."""
    pos, out = 0, []
    for x, y in zip(aln_parent, aln_h5):
        if x != '-':
            pos += 1
            if start <= pos <= end and y != '-':
                out.append(y)
            if pos > end:
                break
    return ''.join(out)

# ---------- PDB parsing / interface ----------
def parse_chains(path):
    chains = {}
    for l in open(path):
        if l.startswith('ATOM'):
            c = l[21]
            rn = l[17:20].strip()
            if rn in aa3to1:
                key = (int(l[22:26]), l[26])
                chains.setdefault(c, {}).setdefault(key, []).append(
                    (float(l[30:38]), float(l[38:46]), float(l[46:54])))
    return chains

def interface_residues(path, antigen_chain, ab_chains, cutoff=5.0):
    ch = parse_chains(path)
    ag = ch[antigen_chain]
    ab_atoms = np.array([a for c in ab_chains for res in ch.get(c, {}).values() for a in res],
                        dtype=np.float64)
    out = set()
    for key, atoms in ag.items():
        arr = np.array(atoms, dtype=np.float64)
        d2 = ((arr[:, None, :] - ab_atoms[None, :, :]) ** 2).sum(-1).min()
        if d2 <= cutoff * cutoff:
            out.add(key)
    return out

# ---------- liabilities ----------
HYDRO = set('FILMVWYA')
def scan_liabilities(cdrs):
    flags = []
    for name, seq in cdrs.items():
        if 'C' in seq:
            flags.append(f"unpaired_cys:{name}x{seq.count('C')}")
        for m in re.finditer(r'N[^P][ST]', seq):
            flags.append(f"n_glyco:{name}@{m.start()+1}({m.group()})")
        for pat, lab in (('NG', 'deamid_NG'), ('NS', 'deamid_NS')):
            k = seq.count(pat)
            if k:
                flags.append(f"{lab}:{name}x{k}")
        for pat, lab in (('DG', 'iso_DG'), ('DS', 'iso_DS')):
            k = seq.count(pat)
            if k:
                flags.append(f"{lab}:{name}x{k}")
    h3 = cdrs.get('VH_CDR3', '')
    ox = h3.count('M') + h3.count('W')
    if ox:
        flags.append(f"oxidation_prone_MW:H3x{ox}")
    run, best = 0, 0
    for ch in h3:
        run = run + 1 if ch in HYDRO else 0
        best = max(best, run)
    if best >= 4:
        flags.append(f"hydrophobic_run:H3>={best}")
    return flags

# ============================== load inputs ==============================
fw_seq = None  # parent scFv from framework PDB chain A (sequential 1-242)
ch = parse_chains(f"{T}/research/sources/germinal_scfv_framework.pdb")
fw_res = sorted(ch['A'].keys(), key=lambda k: (k[0], k[1]))
fw_seq = ''.join('X' for _ in fw_res)  # placeholder, replaced below
# rebuild sequence from residue names
three = {v: k for k, v in aa3to1.items()}
seqmap = {}
for l in open(f"{T}/research/sources/germinal_scfv_framework.pdb"):
    if l.startswith('ATOM'):
        c, rn = l[21], l[17:20].strip()
        if c == 'A' and rn in aa3to1:
            seqmap[(int(l[22:26]), l[26])] = aa3to1[rn]
fw_seq = ''.join(seqmap[k] for k in fw_res)
assert len(fw_seq) == 242, len(fw_seq)

parent_vh, parent_vl = fw_seq[:120], fw_seq[135:]

cdrj = json.load(open(f"{T}/generation/candidates_cdr.json"))
parent_cdrs = cdrj["parent_cdrs"]

# parent CDR intervals (1-based): VH in parent-VH coords; VL in parent-VL coords
VH_INT = {'VH_CDR1': (26, 33), 'VH_CDR2': (51, 58), 'VH_CDR3': (97, 109)}
VL_INT = {'VL_CDR1': (27, 32), 'VL_CDR2': (50, 55), 'VL_CDR3': (89, 97)}
for name, (s, e) in VH_INT.items():
    assert parent_vh[s-1:e] == parent_cdrs[name], (name, parent_vh[s-1:e])
for name, (s, e) in VL_INT.items():
    assert parent_vl[s-1:e] == parent_cdrs[name], (name, parent_vl[s-1:e])

# H5 sequences
recs, name, buf = {}, None, []
for l in open(H5_FASTA):
    if l.startswith('>'):
        if name: recs[name] = ''.join(buf)
        name = l[1:].split('|')[0].strip(); buf = []
    else:
        buf.append(l.strip())
recs[name] = ''.join(buf)
h5_vh, h5_vl = recs['B'], recs['C']
assert (len(h5_vh), len(h5_vl)) == (115, 105)

# ---------- (a) H5 CDR extraction ----------
aln_vh_p, aln_vh_h5 = nw_global(parent_vh, h5_vh)
aln_vl_p, aln_vl_h5 = nw_global(parent_vl, h5_vl)
h5_cdrs = {}
for name, (s, e) in VH_INT.items():
    h5_cdrs[name] = extract_h5_cdr(aln_vh_p, aln_vh_h5, s, e)
for name, (s, e) in VL_INT.items():
    h5_cdrs[name] = extract_h5_cdr(aln_vl_p, aln_vl_h5, s, e)
h5_concat = ''.join(h5_cdrs[k] for k in ['VH_CDR1','VH_CDR2','VH_CDR3','VL_CDR1','VL_CDR2','VL_CDR3'])

# ---------- (b) IS metric ----------
# 35TL chain A vs germinal target: align to establish numbering map
tgt_ch = parse_chains(f"{T}/research/sources/germinal_pdl1_target.pdb")['A']
tgt_res = sorted(tgt_ch.keys(), key=lambda k: (k[0], k[1]))
tgt_seq = ''.join(seqmap.get(k, 'X') for k in tgt_res)  # not used; rebuilt below
tseq = {}
for l in open(f"{T}/research/sources/germinal_pdl1_target.pdb"):
    if l.startswith('ATOM') and l[21] == 'A' and l[17:20].strip() in aa3to1:
        tseq[(int(l[22:26]), l[26])] = aa3to1[l[17:20].strip()]
tgt_seq = ''.join(tseq[k] for k in tgt_res)
assert len(tgt_seq) == 115

tl_ch = parse_chains(PDB_35TL)
tl_res = sorted(tl_ch['A'].keys(), key=lambda k: (k[0], k[1]))
tl_seq = ''.join(aa3to1[[l[17:20].strip() for l in open(PDB_35TL)
                         if l.startswith('ATOM') and l[21] == 'A'
                         and (int(l[22:26]), l[26]) == k][0]] for k in tl_res)

a_tgt, a_tl = nw_global(tgt_seq, tl_seq)
# map 35TL seq index -> germinal numbering (target seq index + target residue number)
tgt_num = {i: k[0] for i, k in enumerate(tgt_res)}
tl_num = {j: k[0] for j, k in enumerate(tl_res)}
tl_to_tgt = {}
i = j = 0
for x, y in zip(a_tgt, a_tl):
    if x != '-': i += 1
    if y != '-': j += 1
    if x != '-' and y != '-':
        tl_to_tgt[tl_num[j - 1]] = tgt_num[i - 1]  # 35TL resnum -> germinal resnum

I_35TL_raw = interface_residues(PDB_35TL, 'A', ('B', 'C'), 5.0)
I_35TL = {tl_to_tgt[r[0]] for r in I_35TL_raw}
unmapped = {r[0] for r in I_35TL_raw} - set(tl_to_tgt)

SCREENED = ['cand_002', 'cand_021', 'cand_034', 'cand_038', 'cand_050', 'cand_053', 'cand_061', 'cand_073']
res = {}
for cid in SCREENED:
    pdb = f"{T}/evaluation/boltz2/{cid}/boltz_results_{cid}/predictions/{cid}/{cid}_model_0.pdb"
    I_c = {r[0] for r in interface_residues(pdb, 'A', ('B', 'C'), 5.0)}
    inter, union = I_c & I_35TL, I_c | I_35TL
    IS = round(len(inter) / len(union), 4) if union else None

    cdrs = cdrj["candidates"][cid]
    per_cdr, per_cdr_detail = {}, {}
    for k in ['VH_CDR1','VH_CDR2','VH_CDR3','VL_CDR1','VL_CDR2','VL_CDR3']:
        pct, m, L = identity_pct(cdrs[k], h5_cdrs[k])
        per_cdr[k] = pct
        per_cdr_detail[k] = {"matches": m, "aln_len": L, "cand": cdrs[k], "h5": h5_cdrs[k]}
    concat_pct, cm, cL = identity_pct(cdrs["cdr_concat"], h5_concat)
    lia = scan_liabilities({k: cdrs[k] for k in ['VH_CDR1','VH_CDR2','VH_CDR3','VL_CDR1','VL_CDR2','VL_CDR3']})

    res[cid] = {
        "cdr_identity_vs_h5_pct": per_cdr,
        "cdr_identity_vs_h5_detail": per_cdr_detail,
        "cdr_identity_concat_vs_h5_pct": concat_pct,
        "cdr_identity_concat_detail": {"matches": cm, "aln_len": cL},
        "is_metric_antigen_jaccard": IS,
        "i_cand_residues": sorted(I_c),
        "i_cand_size": len(I_c),
        "i_intersection": sorted(inter),
        "i_union_size": len(union),
        "liabilities": lia,
        "n_liabilities": len(lia),
    }

out = {
    "node": "W1.5",
    "methods": {
        "h5_cdr_extraction": "Needleman-Wunsch global alignment (match +1, mismatch -1, linear gap -1; same as preflight h5_check) of H5 VH/VL to parent VH/VL; parent CDR intervals mapped through alignment columns; H5 residues at those columns extracted (gaps skipped).",
        "identity": "per-CDR and concatenated-CDR identity vs H5 = NW alignment matches / alignment length (x100). Comparator scope: H5 ONLY - NOT the paper's known-antibody-sequence database.",
        "is_metric": "OUR frozen definition (not the paper's): antigen-side interface residue Jaccard. I = PD-L1 chain A residues with any atom <=5.0 A of antibody chains B+C (VH+VL; input_manifest chain_convention: A=target, B=VH 1-120, C=VL 1-107, linker omitted). IS = |I_cand ∩ I_35TL| / |I_cand ∪ I_35TL| in germinal numbering; lower = more interface novelty under this definition.",
        "numbering_map_35tl": f"35TL chain A ({len(tl_seq)} res, PDB numbering {tl_res[0][0]}..{tl_res[-1][0]}) NW-aligned to 115-res germinal target; map established column-wise ({len(tl_to_tgt)} paired residues; germinal residue 1 has no 35TL counterpart).",
        "liabilities": "CDR-region scan only: unpaired Cys (any CDR Cys; framework disulfide Cys already paired), N-glycosylation N[^P][ST], deamidation NG/NS, isomerization DG/DS, H3 oxidation-prone M+W count, H3 hydrophobic run >=4 (set FILMVWYA). Framework inherited from clinical-parent scaffold; framework liabilities NOT redesigned.",
    },
    "h5_cdrs": {**h5_cdrs, "lengths": {k: len(v) for k, v in h5_cdrs.items()},
                "concat": h5_concat},
    "parent_cdr_lengths": {k: len(v) for k, v in parent_cdrs.items()},
    "i_35tl": {"residues_germinal_numbering": sorted(I_35TL), "size": len(I_35TL),
               "raw_35tl_numbering": sorted(r[0] for r in I_35TL_raw),
               "unmapped_35tl_residues": sorted(unmapped)},
    "candidates": res,
    "input_hashes": {
        "framework_pdb": sha256(f"{T}/research/sources/germinal_scfv_framework.pdb"),
        "target_pdb": sha256(f"{T}/research/sources/germinal_pdl1_target.pdb"),
        "35tl_pdb": sha256(PDB_35TL),
        "h5_fasta": sha256(H5_FASTA),
        "candidates_cdr_json": sha256(f"{T}/generation/candidates_cdr.json"),
    },
}
with open(f"{OUT}/w15_results.json", "w") as f:
    json.dump(out, f, indent=1)

print("H5 CDRs:", {k: (v, len(v)) for k, v in h5_cdrs.items()})
print("I_35TL size:", len(I_35TL), "unmapped:", sorted(unmapped))
print(f"{'cand':8} {'concat%':>8} {'IS':>7} {'n_lia':>5}")
for cid in SCREENED:
    r = res[cid]
    print(f"{cid:8} {r['cdr_identity_concat_vs_h5_pct']:>8} {r['is_metric_antigen_jaccard']:>7} {r['n_liabilities']:>5}  {r['liabilities']}")
print("OK w15_results.json written")
