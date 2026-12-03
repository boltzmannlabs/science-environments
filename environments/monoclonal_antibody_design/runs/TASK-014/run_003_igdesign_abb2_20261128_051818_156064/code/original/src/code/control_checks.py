#!/usr/bin/env python3
"""Task14 new-phase calculator audits: frozen BEFORE any native/candidate scoring.

Two INDEPENDENT nontrivial tests (operator correction to legacy bench-005/008):
  (a) pure proper rigid rotation+translation of identical coordinates must give
      regional RMSD ~0 after Kabsch recovery on the fit framework;
  (b) perturb ONE held-out HCDR3 CA by a known vector d with the 198-CA fit
      framework UNCHANGED; expected regional RMSD = |d|/sqrt(N) for N region CAs
      (13 for HCDR3), framework RMSD must stay 0.
Also verifies sequence echo and chain-role mapping on the real native Fv.
Writes src/results/control_checks.json with numeric outcomes; freezes tolerances.
"""
import json
from pathlib import Path
import numpy as np

N = Path(__file__).resolve().parents[1]
CDR = {"hcdr1": (25, 33), "hcdr2": (50, 58), "hcdr3": (96, 109)}
CDR_IDX = sorted(set(list(range(25, 33)) + list(range(50, 58)) + list(range(96, 109))))
FW = [i for i in range(120) if i not in set(CDR_IDX)] + list(range(120, 227))
THREE = {"ALA":"A","ARG":"R","ASN":"N","ASP":"D","CYS":"C","GLN":"Q","GLU":"E","GLY":"G","HIS":"H",
         "ILE":"I","LEU":"L","LYS":"K","MET":"M","PHE":"F","PRO":"P","SER":"S","THR":"T","TRP":"W",
         "TYR":"Y","VAL":"V"}


def kabsch_fit(P, Q):
    pc, qc = P.mean(0), Q.mean(0)
    U, S, Vt = np.linalg.svd((P - pc).T @ (Q - qc))
    d = np.sign(np.linalg.det(Vt.T @ U.T))
    R = Vt.T @ np.diag([1, 1, d]) @ U.T
    t = qc - R @ pc
    return R, t


def rmsd(P, Q):
    return float(np.sqrt(((P - Q) ** 2).sum(1).mean()))


def regional(fit, ref):
    return {**{k: rmsd(fit[s:e], ref[s:e]) for k, (s, e) in CDR.items()},
            "hcdr123": rmsd(fit[CDR_IDX], ref[CDR_IDX]),
            "fv": rmsd(fit, ref)}


def synthetic_fv(seed=17):
    rng = np.random.default_rng(seed)
    return rng.normal(size=(227, 3)) * 3.0 + np.arange(227)[:, None] * 0.05


def main():
    out = {"tests": {}, "tolerances_frozen": {}}
    rng = np.random.default_rng(101)
    X = synthetic_fv()
    # (a) proper rigid transform (rotation det=+1) + translation
    A = rng.normal(size=(3, 3))
    Qm, _ = np.linalg.qr(A)
    if np.linalg.det(Qm) < 0:
        Qm[:, 0] *= -1
    b = np.array([4.0, -3.0, 7.5])
    Y = (Qm @ X.T).T + b
    R, t = kabsch_fit(Y[FW], X[FW])
    fit = (R @ Y.T).T + t
    rigid = regional(fit, X)
    out["tests"]["rigid_only"] = {"rotation_det": float(np.linalg.det(Qm)), "translation": b.tolist(),
                                  "rmsd": rigid, "max_abs": max(abs(v) for v in rigid.values())}
    assert np.linalg.det(Qm) > 0.999 and max(abs(v) for v in rigid.values()) < 1e-6, rigid

    # (b) single held-out HCDR3 CA (index 100) perturbed by known vector d
    dvec = np.array([2.0, 3.0, 6.0])  # |d| = 7
    Z = X.copy()
    Z[100] += dvec
    R2, t2 = kabsch_fit(Z[FW], X[FW])  # framework unchanged => identity transform
    fit2 = (R2 @ Z.T).T + t2
    pert = regional(fit2, X)
    expected = float(np.linalg.norm(dvec) / np.sqrt(13))
    out["tests"]["single_ca_perturbation"] = {
        "perturbed_index": 100, "region": "hcdr3", "displacement": dvec.tolist(),
        "norm_d": float(np.linalg.norm(dvec)), "N_hcdr3": 13,
        "expected_hcdr3_rmsd": expected, "observed": pert,
        "framework_rmsd": rmsd(fit2[FW], X[FW])}
    assert abs(pert["hcdr3"] - expected) < 1e-6 and abs(pert["hcdr1"]) < 1e-9 and abs(pert["hcdr2"]) < 1e-9
    assert out["tests"]["single_ca_perturbation"]["framework_rmsd"] < 1e-12

    # sequence/chain echo on prepared native Fv PDB
    import csv
    panel = json.loads((Path(__file__).resolve().parents[1] / "inputs/panel.json").read_text())
    ref = panel[0]
    seqs, order = {}, []
    for line in (Path(__file__).resolve().parents[1] / "inputs/fv_osocimab.pdb").read_text().splitlines():
        if line.startswith("ATOM") and line[12:16].strip() == "CA":
            c = line[21]
            if c not in seqs:
                seqs[c] = ""; order.append(c)
            seqs[c] += THREE.get(line[17:20].strip(), "X")
    echo = {"n_chains": len(order), "chain_lengths": {c: len(s) for c, s in seqs.items()},
            "heavy_seq_matches_panel": any(s == ref["vh"] for s in seqs.values()),
            "light_seq_matches_panel": any(s == ref["vl"] for s in seqs.values())}
    out["tests"]["sequence_chain_echo"] = echo
    assert echo["heavy_seq_matches_panel"] and echo["light_seq_matches_panel"]

    # freeze tolerances BEFORE measurements
    out["tolerances_frozen"] = {"rigid_max_rmsd_A": 1e-6,
                                "perturb_rmsd_abs_error_A": 1e-6,
                                "framework_perturb_rmsd_A": 1e-12,
                                "native_identity_rmsd_A": 1e-9,
                                "note": "No threshold retuning after observing native/candidate values."}
    out["disposition_legacy_bench_005_008"] = ("Legacy finding that a pure rigid-only transform has a nonzero "
        "expected RMSD is mathematically incorrect; correct value is ~0 after Kabsch recovery. Legacy "
        "artifact preserved unchanged; this new-phase calculator supersedes it for this phase only.")
    (N / "results/control_checks.json").write_text(json.dumps(out, indent=2))
    print(json.dumps({"rigid_max": out["tests"]["rigid_only"]["max_abs"],
                      "perturb_expected": expected,
                      "perturb_observed": pert["hcdr3"], "echo": echo}, indent=2))


if __name__ == "__main__":
    main()
