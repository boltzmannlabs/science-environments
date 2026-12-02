#!/usr/bin/env python3
"""Build a compact poly-glycine H3 placeholder loop (v3: greedy growth).

WHY A PLACEHOLDER: The remote epitope_abgen service numbers and masks the
selected CDR itself, so an input with the H3 physically deleted fails at
preprocessing ("no masked regions resolved", job 6b044b2f8e07760a3d1b018f,
2026-11-23). The placeholder restores a numberable, maskable loop.

NON-NATIVE GUARANTEE: sequence is poly-glycine; coordinates come from a
deterministic greedy chain growth seeded ONLY by masked-input geometry
(C104/C118 anchor CAs, framework atoms, antigen atoms). No native H3
sequence, coordinate, or contact information is read or used. The service
masks and regenerates this loop; downstream evaluation ignores placeholder
coordinates entirely.

GEOMETRY (v3): grow 19 CA positions one at a time from the C104 anchor.
At each step, sample candidate directions on the unit sphere (fixed RNG
seed), biasing (a) persistence of the previous tangent (loop smoothness),
(b) increasing pull toward the C118 anchor after the loop midpoint, and
(c) clearance from framework/antigen atoms. Pick the candidate CA that
maximizes clearance while keeping CA-CA = 3.8 A. Close onto C118 (last CA
within 3.8 +/- 0.6 A of the anchor). The FULL rebuilt atom set (N/CA/C/O)
is then validated: heavy-atom nonbonded clashes < 2.2 A against every
framework atom with only bonded-neighbor exclusions (105-104, 117-118
peptide bonds), and >= 6 A minimum distance to the antigen. Zero-clash,
antigen-clear loops are written; otherwise the gate fails and nothing is
emitted (all prior failed attempts retained under failed_versions/).
"""
import sys

import numpy as np

H3_TOKENS = ["105", "106", "107", "108", "109", "110", "111", "111A", "111B",
             "111C", "112C", "112B", "112A", "112", "113", "114", "115",
             "116", "117"]
BOND = 3.8
CLASH_CUT = 2.2
AG_MIN_CUT = 6.0
N_RES = len(H3_TOKENS)
SEED = 20261123  # deterministic; campaign seed reused as construction seed
N_CAND = 96
N_TRIALS = 400


def read_atoms(path):
    return [line for line in open(path) if line.startswith("ATOM")]


def fmt(serial, name, resn, chain, num, icode, xyz):
    return (f"ATOM  {serial:5d} {name:>4s} {resn:>3s} {chain}{num:4d}{icode:1s}   "
            f"{xyz[0]:8.3f}{xyz[1]:8.3f}{xyz[2]:8.3f}"
            f"{1.0:6.2f}{0.0:6.2f}\n")


def build_atoms(cas, w_ref):
    atoms = []
    for i, pos in enumerate(cas):
        tang = cas[min(i + 1, N_RES - 1)] - cas[max(i - 1, 0)]
        tang = tang / np.linalg.norm(tang)
        perp = np.cross(tang, w_ref)
        perp = perp / np.linalg.norm(perp)
        N = pos - 1.33 * tang
        C = pos + 1.33 * tang
        O = C + 1.23 * perp
        for name, xyz in (("N", N), ("CA", pos), ("C", C), ("O", O)):
            atoms.append((H3_TOKENS[i], name, xyz))
    return atoms


def nonbonded_clashes(atoms, env):
    """Full-atom clash test vs framework. Only justified bonded-neighbor
    contacts are excluded: residue 105 vs flank 104, residue 117 vs flank 118.
    Whole flanking residues stay in the environment."""
    P = np.array([a[2] for a in atoms])
    Q = np.array([a[2] for a in env])
    D = np.linalg.norm(P[:, None, :] - Q[None, :, :], axis=2)
    mask = D < CLASH_CUT
    res_idx = np.array([H3_TOKENS.index(a[0]) for a in atoms])
    env_key = np.array([a[0] for a in env])
    for i_res, flank in ((0, "104"), (N_RES - 1, "118")):
        rows = np.where(res_idx == i_res)[0]
        cols = np.where(env_key == flank)[0]
        if len(rows) and len(cols):
            mask[np.ix_(rows, cols)] = False
    ii, jj = np.where(mask)
    return [(atoms[i][0], env[j][0], round(float(D[i, j]), 2))
            for i, j in zip(ii, jj)]


def main(src, dst, antigen_path=None):
    lines = read_atoms(src)
    ca = {}
    for l in lines:
        if l[21] == "C" and l[12:16].strip() == "CA":
            ca[l[22:27].strip()] = np.array(
                [float(l[30:38]), float(l[38:46]), float(l[46:54])])
    A = ca["104"]
    B = ca["118"]

    env = [(l[22:27].strip(), l[12:16].strip(),
            np.array([float(l[30:38]), float(l[38:46]),
                      float(l[46:54])])) for l in lines]
    env_P = np.array([a[2] for a in env])
    ag_Q = None
    if antigen_path:
        ag_Q = np.array([[float(l[30:38]), float(l[38:46]),
                          float(l[46:54])]
                         for l in read_atoms(antigen_path)])

    rng = np.random.default_rng(SEED)

    def clearance(p):
        d_fw = float(np.linalg.norm(env_P - p, axis=1).min())
        d_ag = (float(np.linalg.norm(ag_Q - p, axis=1).min())
                if ag_Q is not None else 1e9)
        return d_fw, d_ag

    best = None
    for trial in range(N_TRIALS):
        cas = [A.copy()]
        tang = None
        ok = True
        for i in range(N_RES):
            # candidate directions
            v = rng.normal(size=(N_CAND, 3))
            v /= np.linalg.norm(v, axis=1)[:, None]
            if tang is not None:
                persist = 0.55 + 0.25 * rng.random()
                v = v + persist * tang[None, :]
                v /= np.linalg.norm(v, axis=1)[:, None]
            # pull toward B grows after midpoint
            frac = (i + 1) / N_RES
            if frac > 0.45:
                to_b = B - cas[-1]
                to_b /= np.linalg.norm(to_b)
                w_pull = min(1.0, (frac - 0.45) * 2.2)
                v = v + w_pull * to_b[None, :]
                v /= np.linalg.norm(v, axis=1)[:, None]
            cand = cas[-1][None, :] + BOND * v
            # score: framework clearance (capped), antigen clearance
            d_fw = np.linalg.norm(cand[:, None, :] - env_P[None, :, :],
                                  axis=2).min(axis=1)
            sc = np.minimum(d_fw, 8.0)
            if ag_Q is not None:
                d_ag = np.linalg.norm(cand[:, None, :] - ag_Q[None, :, :],
                                      axis=2).min(axis=1)
                sc = sc + np.minimum(d_ag, 12.0) * 0.5
                if (d_ag < AG_MIN_CUT).all() is False:
                    sc = sc - (d_ag < AG_MIN_CUT) * 6.0
            j = int(np.argmax(sc))
            nxt = cand[j]
            new_tang = nxt - cas[-1]
            new_tang /= np.linalg.norm(new_tang)
            cas.append(nxt)
            tang = new_tang
        cas = np.array(cas[1:])
        # closure: last CA within one bond of anchor B
        if abs(np.linalg.norm(cas[-1] - B) - BOND) > 0.6:
            continue
        w_ref = np.cross(cas[-1] - cas[0], B - A)
        w_ref /= np.linalg.norm(w_ref)
        atoms = build_atoms(cas, w_ref)
        fw_clash = nonbonded_clashes(atoms, env)
        P = np.array([a[2] for a in atoms])
        ag_d = (float(np.linalg.norm(P[:, None, :] - ag_Q[None, :, :],
                                     axis=2).min())
                if ag_Q is not None else 1e9)
        score = (len(fw_clash), -ag_d)
        if best is None or score < best[0]:
            best = (score, cas, atoms, fw_clash, ag_d, trial)
        if len(fw_clash) == 0 and ag_d >= AG_MIN_CUT:
            break

    if best is None:
        raise SystemExit("no closed trial found; GATE FAILED")
    (score, cas, atoms, fw_clash, ag_d, trial) = best
    print(f"chosen trial={trial}")
    print(f"framework nonbonded clashes(<{CLASH_CUT}A, bonded-excluded): "
          f"{len(fw_clash)}")
    for c in fw_clash[:15]:
        print("  clash:", c)
    print(f"antigen min distance: {ag_d:.2f} A (cut {AG_MIN_CUT})")
    d_in = [np.linalg.norm(cas[i + 1] - cas[i]) for i in range(len(cas) - 1)]
    print(f"CA-CA spacing min/max: {min(d_in):.2f}/{max(d_in):.2f} A")
    print(f"anchor->first/last bridge CA: "
          f"{np.linalg.norm(cas[0] - A):.2f}/"
          f"{np.linalg.norm(cas[-1] - B):.2f} A")
    ext = np.linalg.norm(cas - (A + B) / 2, axis=1).max()
    print(f"max loop extent from anchor midpoint: {ext:.2f} A")
    if len(fw_clash) > 0 or ag_d < AG_MIN_CUT:
        raise SystemExit("GATE FAILED: placeholder not physically valid; "
                         "not written")

    serial = 10000
    bridge = []
    for key, name, xyz in atoms:
        icode = " " if key.isdigit() else key[-1]
        num = int("".join(ch for ch in key if ch.isdigit()))
        bridge.append(fmt(serial, name, "GLY", "C", num, icode, xyz))
        serial += 1
    out_lines = list(lines)
    insert_at = None
    for idx, l in enumerate(out_lines):
        if l[21] == "C" and l[22:27].strip() == "104":
            insert_at = idx + 1
    if insert_at is None:
        raise SystemExit("anchor residue 104 not found")
    out_lines = out_lines[:insert_at] + bridge + out_lines[insert_at:]
    with open(dst, "w") as fh:
        fh.write("".join(out_lines))
    print(f"GATE PASSED; bridge written: {dst} ({len(bridge)} atom rows, "
          f"{N_RES} GLY)")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
