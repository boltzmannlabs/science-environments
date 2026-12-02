#!/usr/bin/env python
"""W3.collect - parse DiffAb outputs -> paired FASTA + gates.

Framework protection is verified against the tool's OWN observed construct
(REF1.pdb, saved by design_for_pdb from preprocess_antibody_structure):
 - sequence byte-identity outside CDR-H3/L3 (Chothia-token aligned)
 - framework CA-RMSD (token-aligned)
Observed-vs-full construct note: DiffAb parses light chains with
max_resseq=106 (Chothia end of Fv), cropping our terminal framework K107.
All other VL framework residues are checked; K107 is restored from the
stage-0 construct for the paired FASTA (documented adapter; raw PDBs kept
unmodified). Heavy chain is NOT truncated (max Chothia number <= 113).
"""
import json, hashlib, sys, csv
from pathlib import Path
import numpy as np
from Bio import PDB
from Bio.Data import SCOPData

RUN = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison/runs/W3")
OUTROOT = sorted((Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison/runs/out_h3l3_n32_raw") / "w3_h3l3_codesign_h3l3").glob("stage0_complex.pdb_*"))[-1]
OUTDIR = OUTROOT / "MultipleCDRs"
REF_OBS = OUTDIR / "REF1.pdb"           # tool's own observed construct
PREP = RUN / "inputs" / "prep_stage0_complex_chothia.pdb"  # full construct (chothia)

CDR_TOKENS = {
    "H": ["95", "96", "97", "98", "99", "100", "100A", "101", "102"],
    "L": ["89", "90", "91", "92", "93", "94", "95", "95A", "96", "97"],
}
H3_WINDOW, L3_WINDOW = (7, 18), (9, 11)

def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def tok(r):
    return f"{r.id[1]}{r.id[2].strip()}"

def chain_map(path):
    model = PDB.PDBParser(QUIET=True).get_structure("x", path)[0]
    return {c.id: [r for r in c.get_residues() if r.id[0] == " "] for c in model}

def one(r):
    return SCOPData.protein_letters_3to1.get(r.resname, "X")

report = {"step": "W3.collect", "candidates": [], "violations": []}

ref_obs = chain_map(REF_OBS)
prep = chain_map(PREP)
VL_TERMINAL_TOKEN = "107"  # cropped by tool convention (max_resseq=106)
vl_terminal_aa = one(prep["L"][-1])
assert tok(prep["L"][-1]) == VL_TERMINAL_TOKEN
report["observed_vs_full_construct"] = {
    "H": {"observed_residues": len(ref_obs["H"]), "full_residues": len(prep["H"]),
          "truncation": "none"},
    "L": {"observed_residues": len(ref_obs["L"]), "full_residues": len(prep["L"]),
          "truncation": f"terminal {VL_TERMINAL_TOKEN} ({vl_terminal_aa}) cropped by DiffAb parser "
                        f"convention (max_resseq=106, Chothia end of light Fv); absent in tool REF1 "
                        f"reference as well; restored from stage-0 construct for FASTA output only"},
}

def kabsch_rmsd(P, Q):
    Pc, Qc = P.mean(0), Q.mean(0)
    P0, Q0 = P - Pc, Q - Qc
    U, S, Vt = np.linalg.svd(P0.T @ Q0)
    d = np.sign(np.linalg.det(U @ Vt))
    R = U @ np.diag([1, 1, d]) @ Vt
    return float(np.sqrt((((P0 @ R) - Q0) ** 2).sum() / len(P)))

ref_seqs = {cid: "".join(one(r) for r in res) for cid, res in ref_obs.items()}
ref_by_tok = {cid: {tok(r): r for r in res} for cid, res in ref_obs.items()}

designed = sorted(OUTDIR.glob("[0-9]" * 4 + ".pdb"))
report["raw_count"] = len(designed)

seen, rows = {}, []
for p in designed:
    sid = p.stem
    cand = {"sample_id": sid, "pdb": str(p), "pdb_sha256": sha256(p)}
    des = chain_map(p)

    if not all(c in des for c in ("H", "L", "A")):
        report["violations"].append({"sample": sid, "issue": f"chains {sorted(des)}"})
        continue

    ag_seq = "".join(one(r) for r in des["A"])
    cand["antigen_seq_identical"] = ag_seq == ref_seqs["A"]
    cand["antigen_ca_rmsd_A"] = round(kabsch_rmsd(
        np.array([r["CA"].coord for r in des["A"]]),
        np.array([r["CA"].coord for r in ref_obs["A"]])), 4)

    cdr_seqs = {}
    for cid in ("H", "L"):
        res = des[cid]
        fw = [r for r in res if tok(r) not in CDR_TOKENS[cid]]
        cdr = [r for r in res if tok(r) in CDR_TOKENS[cid]]
        fw_map = {tok(r): one(r) for r in fw}
        ref_fw_map = {tok(r): one(r) for r in ref_obs[cid] if tok(r) not in CDR_TOKENS[cid]}
        shared = sorted(set(fw_map) & set(ref_fw_map))
        ident = (all(fw_map[t] == ref_fw_map[t] for t in shared)
                 and len(shared) == len(ref_fw_map) == len(fw_map))
        P = np.array([{tok(r): r for r in res}[t]["CA"].coord for t in shared])
        Q = np.array([ref_by_tok[cid][t]["CA"].coord for t in shared])
        cand[f"{cid}_framework_seq_identity"] = bool(ident)
        cand[f"{cid}_framework_ca_rmsd_A"] = round(kabsch_rmsd(P, Q), 4)
        cand[f"{cid}_cdr_tokens_found"] = len(cdr)
        cdr_seqs[cid] = "".join(one(r) for r in cdr)
        if not ident:
            bad = [t for t in shared if fw_map[t] != ref_fw_map[t]][:5]
            report["violations"].append({"sample": sid, "chain": cid,
                                         "issue": f"framework mismatch at {bad}"})

    h3, l3 = cdr_seqs["H"], cdr_seqs["L"]
    vh = "".join(one(r) for r in des["H"])
    vl_obs = "".join(one(r) for r in des["L"])
    vl_full = vl_obs + vl_terminal_aa  # restore tool-cropped terminal framework residue
    cand["vl_observed_len"], cand["vl_full_len"] = len(vl_obs), len(vl_full)
    cand["vl_terminal_restored"] = vl_terminal_aa

    cand["h3_seq"], cand["l3_seq"] = h3, l3
    cand["h3_len"], cand["l3_len"] = len(h3), len(l3)
    cand["h3_in_window"] = H3_WINDOW[0] <= len(h3) <= H3_WINDOW[1]
    cand["l3_in_window"] = L3_WINDOW[0] <= len(l3) <= L3_WINDOW[1]
    cand["vh"], cand["vl"] = vh, vl_full

    key = (vh, vl_full)
    cand["duplicate_of"] = seen.get(key)
    if key not in seen:
        seen[key] = sid
    report["candidates"].append(cand)
    rows.append(cand)

uniq = [c for c in rows if c["duplicate_of"] is None]
fw_leaks = [v for v in report["violations"] if "framework mismatch" in v.get("issue", "")]

report["counts"] = {
    "raw_samples": len(rows),
    "unique_candidates": len(uniq),
    "duplicates_removed": len(rows) - len(uniq),
    "framework_sequence_violations": len(fw_leaks),
    "out_of_window_flagged": len([c for c in uniq if not (c["h3_in_window"] and c["l3_in_window"])]),
    "in_window_clean": len([c for c in uniq if c["h3_in_window"] and c["l3_in_window"]
                            and c["H_framework_seq_identity"] and c["L_framework_seq_identity"]
                            and c["antigen_seq_identical"]]),
}
report["framework_check"] = {
    "reference": "tool's own observed construct (MultipleCDRs/REF1.pdb)",
    "rule": "sequence outside CDR-H3/L3 byte-identical (Chothia-token aligned); framework CA-RMSD reported; VL terminal K107 tool-cropped -> restored from stage-0 for FASTA only",
    "max_H_framework_ca_rmsd_A": max((c["H_framework_ca_rmsd_A"] for c in rows), default=None),
    "max_L_framework_ca_rmsd_A": max((c["L_framework_ca_rmsd_A"] for c in rows), default=None),
    "max_antigen_ca_rmsd_A": max((c["antigen_ca_rmsd_A"] for c in rows), default=None),
    "all_framework_seq_identical": len(fw_leaks) == 0,
}

n_ok = 0
with open(RUN / "w3_candidates.fasta", "w") as f:
    for c in uniq:
        if not (c["h3_in_window"] and c["l3_in_window"] and c["H_framework_seq_identity"]
                and c["L_framework_seq_identity"] and c["antigen_seq_identical"]):
            continue
        cid = f"w3_diffab_{int(c['sample_id']):03d}"
        f.write(f">{cid}_VH h3={c['h3_seq']} len={c['h3_len']}\n{c['vh']}\n")
        f.write(f">{cid}_VL l3={c['l3_seq']} len={c['l3_len']}\n{c['vl']}\n")
        n_ok += 1
report["counts"]["fasta_records"] = n_ok * 2
report["counts"]["candidates_in_fasta"] = n_ok

with open(RUN / "w3_cdr_table.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["candidate_id", "sample_id", "h3_seq", "h3_len", "l3_seq", "l3_len",
                                      "h3_in_window", "l3_in_window", "H_framework_seq_identity",
                                      "L_framework_seq_identity", "H_framework_ca_rmsd_A",
                                      "L_framework_ca_rmsd_A", "antigen_seq_identical", "antigen_ca_rmsd_A",
                                      "vl_observed_len", "vl_full_len", "vl_terminal_restored",
                                      "duplicate_of", "pdb"], extrasaction="ignore")
    w.writeheader()
    for c in uniq:
        w.writerow({"candidate_id": f"w3_diffab_{int(c['sample_id']):03d}", **c})

report["state"] = "blocked_framework_leak" if fw_leaks else "completed"
(RUN / "w3_collect.json").write_text(json.dumps(report, indent=2))
print(json.dumps(report["counts"], indent=2))
print("framework_check:", json.dumps(report["framework_check"]))
print("STATE:", report["state"])
sys.exit(1 if fw_leaks else 0)
