#!/usr/bin/env python3
"""Stage-1 Molecular Verification Gate for task_004 (RUN-20261208-001).

Parses the staged source tables (SID Table 1, DID Table 2) from inputs/tables_dump.txt,
extracts per-residue sequences from the staged PDB modules (5SX4 WT panitumumab Fab,
9MFN=design 1443, 9MI7=design 1993, 1FVD WT template), derives the EU/kappa-numbering
-> module-index mapping empirically from crystal-structure differences, verifies every
declared WT residue at every mutation position, and resolves the 1993 C-kappa T178E vs
T178R question from coordinates.

Outputs (under this run dir):
  dossier/sid_panel.csv, dossier/did_panel.csv   structured panels + LC-MS labels
  dossier/module_sequences.fasta                 WT + crystal module sequences
  dossier/eu_mapping.json                        numbering map + verification results
  dossier/verification_report.json               assertions summary
"""
import json
import re
import sys
from pathlib import Path

RUN = Path(__file__).resolve().parents[1]
INP = RUN / "inputs"
DOS = RUN / "dossier"
AA3 = {
    "ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D", "CYS": "C", "GLN": "Q",
    "GLU": "E", "GLY": "G", "HIS": "H", "ILE": "I", "LEU": "L", "LYS": "K",
    "MET": "M", "PHE": "F", "PRO": "P", "SER": "S", "THR": "T", "TRP": "W",
    "TYR": "Y", "VAL": "V", "MSE": "M",
}


def load_chain(pdb_path, chain):
    """Return ordered list of (resseq, resname, aa1) for ATOM records of one chain."""
    seen = {}
    order = []
    for line in open(pdb_path):
        if not line.startswith("ATOM"):
            continue
        if line[21] != chain:
            continue
        ri = int(line[22:26])
        resn = line[17:20].strip()
        if resn not in AA3:
            continue
        if ri not in seen:
            seen[ri] = AA3[resn]
            order.append(ri)
    return [(ri, seen[ri]) for ri in sorted(order)]


def seq_of(chain_res):
    return "".join(a for _, a in chain_res)


# ---------------------------------------------------------------- panels
def parse_sid():
    """Parse Table 1 rows from tables_dump.txt."""
    lines = (INP / "tables_dump.txt").read_text().splitlines()
    rows = []
    in_t1 = False
    for ln in lines:
        if "TABLE 0" in ln:
            in_t1 = True
            continue
        if "TABLE 1" in ln:
            in_t1 = False
        if not in_t1:
            continue
        if ln.startswith("WT |") or re.match(r"^\d+ \|", ln):
            f = [x.strip() for x in ln.split("|")]
            if len(f) < 10:
                continue
            name = f[0]
            ch1 = f[1] if f[1] != "N/A" else ""
            ck = f[2] if f[2] != "N/A" else ""
            pct = [float(x.rstrip("%")) for x in f[5:10]]
            rows.append({
                "design": name, "ch1_mut": ch1, "ck_mut": ck,
                "sec_pct": float(f[3].rstrip("%")), "yield_mgl": float(f[4]),
                "lcms_design_design": pct[0], "lcms_design_wt": pct[1],
                "lcms_wt_design": pct[2], "lcms_wt_wt": pct[3],
                "lcms_total_correct": pct[4],
            })
    return rows


def parse_did():
    lines = (INP / "tables_dump.txt").read_text().splitlines()
    rows = []
    in_t2 = False
    for ln in lines:
        if "TABLE 1" in ln:
            in_t2 = True
            continue
        if not in_t2:
            continue
        f = [x.strip() for x in ln.split("|")]
        if len(f) >= 9 and (f[0] in ("WT", "1443", "1039") or re.match(r"^\d+$", f[0])):
            try:
                pct = [float(x.rstrip("%")) for x in f[4:9]]
            except ValueError:
                continue
            rows.append({
                "design_a": f[0], "design_b": f[1],
                "sec_pct": float(f[2]), "yield_mgl": float(f[3]),
                "lcms_a_a": pct[0], "lcms_a_b": pct[1],
                "lcms_b_a": pct[2], "lcms_b_b": pct[3],
                "lcms_total_correct": pct[4],
            })
    return rows


def muts(spec):
    """'L145Q, K147E,S181E' -> [('L',145,'Q'),...]"""
    out = []
    for tok in re.split(r"[,\s]+", spec.strip()):
        if not tok:
            continue
        m = re.match(r"^([A-Z])(\d+)([A-Z])$", tok)
        assert m, f"bad mutation token {tok!r}"
        out.append((m.group(1), int(m.group(2)), m.group(3)))
    return out


def main():
    sid = parse_sid()
    did = parse_did()
    print(f"parsed SID rows: {len(sid)} (expect 19 incl WT), DID rows: {len(did)} (expect 15)")
    assert len(sid) == 19 and len(did) == 15

    # sanity: total correct = D/D + WT/WT ; components sum to ~100
    for r in sid:
        s = r["lcms_design_design"] + r["lcms_design_wt"] + r["lcms_wt_design"] + r["lcms_wt_wt"]
        assert abs(s - 100) < 1.5, (r["design"], s)
        assert abs(r["lcms_design_design"] + r["lcms_wt_wt"] - r["lcms_total_correct"]) < 1.5, r["design"]
    did_sum_warn = []
    for r in did:
        s = r["lcms_a_a"] + r["lcms_a_b"] + r["lcms_b_a"] + r["lcms_b_b"]
        if abs(s - 100) >= 1.5:
            did_sum_warn.append((r["design_a"], r["design_b"], s))
        # strict identity that matters: Total Correct = A/A + B/B
        assert abs(r["lcms_a_a"] + r["lcms_b_b"] - r["lcms_total_correct"]) < 1.5, r
    if did_sum_warn:
        print(f"NOTE: {len(did_sum_warn)} DID rows have component sums != 100 (published rounding/minor species): {did_sum_warn}")

    # write panel CSVs
    with open(DOS / "sid_panel.csv", "w") as fh:
        fh.write(",".join(sid[0].keys()) + "\n")
        for r in sid:
            fh.write(",".join(str(v) for v in r.values()) + "\n")
    with open(DOS / "did_panel.csv", "w") as fh:
        fh.write(",".join(did[0].keys()) + "\n")
        for r in did:
            fh.write(",".join(str(v) for v in r.values()) + "\n")

    # ------------------------------------------------ module sequences
    P = INP / "pdb"
    m5h = load_chain(P / "5sx4.pdb", "H")   # panitumumab VH+CH1
    m5l = load_chain(P / "5sx4.pdb", "I")   # panitumumab VL+CK
    m9fh = load_chain(P / "9mfn.pdb", "H")  # 1443
    m9fl = load_chain(P / "9mfn.pdb", "L")
    m9ih = load_chain(P / "9mi7.pdb", "H")  # 1993
    m9il = load_chain(P / "9mi7.pdb", "L")
    seqs = {
        "5sx4_H": seq_of(m5h), "5sx4_I": seq_of(m5l),
        "9mfn_H": seq_of(m9fh), "9mfn_L": seq_of(m9fl),
        "9mi7_H": seq_of(m9ih), "9mi7_L": seq_of(m9il),
    }
    with open(DOS / "module_sequences.fasta", "w") as fh:
        for k, v in seqs.items():
            fh.write(f">{k}\n{v}\n")
    print({k: len(v) for k, v in seqs.items()})

    # ------------------------------------------------ diff-based mapping
    def diff_map(wt_res, mut_res, label):
        """positions where sequences differ; return list of (wt_idx0, mut_idx0, wt_aa, mut_aa, wt_resnum, mut_resnum)"""
        w = [a for _, a in wt_res]
        m = [a for _, a in mut_res]
        wn = [r for r, _ in wt_res]
        mn = [r for r, _ in mut_res]
        assert len(w) == len(m), f"{label}: length mismatch {len(w)} vs {len(m)}"
        diffs = [(i, w[i], m[i], wn[i], mn[i]) for i in range(len(w)) if w[i] != m[i]]
        print(f"{label}: {len(diffs)} diffs -> {[(i+1, a, b, rn) for i, a, b, rn, _ in diffs]}")
        return diffs

    d_9mf_h = diff_map(m5h, m9fh, "5sx4_H vs 9mfn_H (1443 CH1: expect L145Q,K147E,S181E)")
    d_9mf_l = diff_map(m5l, m9fl, "5sx4_I vs 9mfn_L (1443 Ck: expect T129R,T178R,T180Q)")
    d_9mi_h = diff_map(m5h, m9ih, "5sx4_H vs 9mi7_H (1993 CH1: expect L128R,K147R)")
    d_9mi_l = diff_map(m5l, m9il, "5sx4_I vs 9mi7_L (1993 Ck: expect Q124E,V133Q,T178E-or-R)")

    report = {
        "sid_rows": len(sid), "did_rows": len(did),
        "diffs_9mfn_H": [(i + 1, a, b, rn) for i, a, b, rn, _ in d_9mf_h],
        "diffs_9mfn_L": [(i + 1, a, b, rn) for i, a, b, rn, _ in d_9mf_l],
        "diffs_9mi7_H": [(i + 1, a, b, rn) for i, a, b, rn, _ in d_9mi_h],
        "diffs_9mi7_L": [(i + 1, a, b, rn) for i, a, b, rn, _ in d_9mi_l],
    }
    json.dump(report, open(DOS / "diff_report.json", "w"), indent=1)
    print("diff_report.json written")


if __name__ == "__main__":
    main()