#!/usr/bin/env python3
"""RUN-20261208-001 Stage-3: interface & confidence analysis of Boltz-2 complexes.

Reads each boltz2_predictions/<pair>/results/boltz_results_*/predictions/*/<name>_model_0.cif
via gemmi; converts to PDB in-memory for freesasa. Computes:
  - global confidence (score, iptm, ptm, complex_plddt/iplddt, per-chain ptm)
  - per-region mean pLDDT of chain A (N-domain / linker / C-domain by sequence position)
  - heavy-atom contacts <=4.5 A: region x antigen-chain; clashes <2.5 A
  - SASA/BSA per region and per antigen chain (freesasa, Shrake-Rupley)
  - head-target mapping (which tandem region engages which antigen)
Writes per-pair analysis.json and aggregate results metrics.csv.
"""
import json, sys, csv, tempfile, os, itertools
from pathlib import Path
import numpy as np
import gemmi
import freesasa

freesasa.setVerbosity(freesasa.silent)

RUN = Path(__file__).resolve().parents[1]
PRED = RUN / "boltz2_predictions"
ENV = RUN.parents[2]
RESULTS = ENV / "results" / "task_001_tnf_il23_tandem_vhh_design" / "RUN-20261208-001"
RESULTS.mkdir(parents=True, exist_ok=True)

CONS = json.loads((RUN / "code" / "constructs.json").read_text())
SEQ_BY_ID = {c["id"]: c["sequence"] for c in CONS["constructs"]}
DOMAIN_LEN = 115

AA3 = set(gemmi.tabulate_residues.__doc__ or "") if False else None

def heavy_atoms(res):
    return [a for a in res if not a.is_hydrogen()]

def region_sasa(st, tmpdir, sel_fn, full_pdb):
    """SASA (A^2) of atoms selected by sel_fn(chain_name, residue) on structure st.

    full_pdb: path to the complete complex written as PDB (gemmi); selection is
    done by filtering ATOM records (chain col 21, resSeq cols 22:26).
    """
    lines_out = []
    for line in open(full_pdb):
        if not line.startswith(("ATOM", "HETATM")):
            continue
        if line[76:78].strip() == "H" or (not line[76:78].strip() and line[12:16].strip().startswith("H") and line[12:16].strip()[1:2].isdigit()):
            continue  # skip hydrogens (heavy atoms only)
        chain = line[21]
        try:
            resnum = int(line[22:26])
        except ValueError:
            continue
        # reconstruct a dummy residue object for the predicate
        resname = line[17:20].strip()
        class _R: pass
        r = _R(); r.seqid = gemmi.SeqId(resnum, " "); r.name = resname; r.het = False
        if sel_fn(chain, r):
            lines_out.append(line)
    if not lines_out:
        return 0.0
    with tempfile.NamedTemporaryFile("w", suffix=".pdb", dir=tmpdir, delete=False) as fh:
        fh.write("".join(lines_out))
        tmp = fh.name
    try:
        r = freesasa.calcSasa(freesasa.Structure(tmp))
        return r.total()
    finally:
        os.unlink(tmp)

def analyze_pair(pair_dir):
    pid = pair_dir.name
    cid, target = pid.split("__", 1)
    subdirs = list((pair_dir / "results").glob("boltz_results_*")) if (pair_dir / "results").exists() else []
    if not subdirs:
        return None
    pdirs = [p for p in subdirs[0].glob("predictions/*") if p.is_dir()]
    if not pdirs:
        return {"pair_id": pid, "status": "no_predictions"}
    pdir = pdirs[0]
    cifs = list(pdir.glob("*_model_0.cif"))
    if not cifs:
        return {"pair_id": pid, "status": "no_cif"}
    cif = cifs[0]
    confs = list(pdir.glob("confidence_*_model_0.json"))
    conf = json.loads(confs[0].read_text()) if confs else {}

    st = gemmi.read_structure(str(cif))
    st.setup_entities()
    model = st[0]
    chains = {ch.name: ch for ch in model}
    if "A" not in chains:
        return {"pair_id": pid, "status": "no_chain_A", "chains": list(chains)}

    seq = SEQ_BY_ID[cid]
    L = len(seq)
    n_link = L - 2 * DOMAIN_LEN
    order = next(c["domain_order"] for c in CONS["constructs"] if c["id"] == cid)
    d1_name, d2_name = order.split("-")

    chA = chains["A"]
    residues = [r for r in chA]
    # map residue numbering: assume sequential from 1 over construct length
    base = residues[0].seqid.num
    assert len(residues) == L, f"{pid}: chain A has {len(residues)} residues, expected {L}"
    # region by 0-based sequence index
    def region_of(ri):  # ri = 0-based index into chain A residues
        if ri < DOMAIN_LEN: return ranges["N"]
        if ri < DOMAIN_LEN + n_link: return "LINK"
        return "C"
    ranges = {"N": (1, DOMAIN_LEN), "LINK": (DOMAIN_LEN + 1, DOMAIN_LEN + n_link), "C": (DOMAIN_LEN + n_link + 1, L)}
    ranges = {"N": (base + 0, base + DOMAIN_LEN - 1),
              "LINK": (base + DOMAIN_LEN, base + DOMAIN_LEN + n_link - 1),
              "C": (base + DOMAIN_LEN + n_link, base + L - 1)}
    region_names = {"N": d1_name, "LINK": "LINKER", "C": d2_name}

    # pLDDT per residue (B-factors)
    def mean_plddt(lo, hi):
        vals = [a.b_iso for r in chA if lo <= r.seqid.num <= hi for a in heavy_atoms(r)]
        return round(float(np.mean(vals)), 2) if vals else None

    other = sorted(c for c in chains if c != "A")

    out = {
        "pair_id": pid, "construct": cid, "target": target, "status": "ok",
        "cif": str(cif.relative_to(RUN)),
        "confidence": {k: conf.get(k) for k in ["confidence_score", "iptm", "ptm",
                                                  "complex_plddt", "complex_iplddt",
                                                  "complex_ipde", "complex_pde"]},
        "chains_atoms": {c: sum(len(heavy_atoms(r)) for r in chains[c]) for c in chains},
        "domain_order": order,
        "domain_ranges": {k: list(v) for k, v in ranges.items()},
        "region_names": region_names,
        "mean_plddt_by_region": {region_names[k]: mean_plddt(*v) for k, v in ranges.items()},
    }

    # ---- contacts & clashes (vectorized per region x other chain) ----
    def xyz_of(ch, lo=None, hi=None):
        pts, resids = [], []
        for r in ch:
            if lo is not None and not (lo <= r.seqid.num <= hi):
                continue
            for a in heavy_atoms(r):
                pts.append([a.pos.x, a.pos.y, a.pos.z])
                resids.append((r.seqid.num, a.name))
        return np.array(pts), resids

    ct, clash = {}, {}
    for oc in other:
        B, _ = xyz_of(chains[oc])
        if len(B) == 0:
            continue
        for rk, (lo, hi) in ranges.items():
            A, _ = xyz_of(chA, lo, hi)
            if len(A) == 0:
                continue
            n45, nc25, dmin = 0, 0, np.inf
            for i in range(0, len(A), 1500):
                d = np.linalg.norm(A[i:i+1500, None, :] - B[None, :, :], axis=2)
                n45 += int((d <= 4.5).sum())
                nc25 += int((d < 2.5).sum())
                dmin = min(dmin, float(d.min()))
            key = f"{region_names[rk]}|{oc}"
            ct[key] = {"contacts_4.5A": n45, "min_dist": round(dmin, 2)}
            if nc25:
                clash[key] = nc25
    out["contacts"] = ct
    out["clashes_lt_2.5A"] = clash

    # intra-tandem N-C proximity (connectivity sanity, 6 A)
    AN, _ = xyz_of(chA, *ranges["N"])
    AC, _ = xyz_of(chA, *ranges["C"])
    AL, _ = xyz_of(chA, *ranges["LINK"])
    dNC = min(float(np.linalg.norm(AN[:, None] - AC[None], axis=2).min()), 99)
    out["intra_tandem"] = {
        "N_C_min_dist_6A": round(dNC, 2),
        "N_LINK_min_dist": round(min(float(np.linalg.norm(AN[:, None] - AL[None], axis=2).min()), 99), 2),
        "LINK_C_min_dist": round(min(float(np.linalg.norm(AL[:, None] - AC[None], axis=2).min()), 99), 2),
    }

    # head-target mapping: regions with >5 contacts to an antigen chain
    out["head_target_mapping"] = {
        region_names[rk]: [oc for oc in other if ct.get(f"{region_names[rk]}|{oc}", {}).get("contacts_4.5A", 0) > 5]
        for rk in ranges
    }

    # ---- SASA / BSA ----
    try:
        with tempfile.TemporaryDirectory() as tmpdir:
            full = os.path.join(tmpdir, "full.pdb")
            st.write_pdb(full)

            def sasa_of_lines(lines):
                if not lines:
                    return 0.0
                p = os.path.join(tmpdir, "sel.pdb")
                with open(p, "w") as fh:
                    fh.write("".join(lines))
                try:
                    return freesasa.calc(freesasa.Structure(p)).totalArea()
                finally:
                    os.unlink(p)

            all_lines = [l for l in open(full) if l.startswith(("ATOM", "HETATM"))
                         and l[76:78].strip() != "H"]
            tot_complex = sasa_of_lines(all_lines)

            def lines_for(chain=None, lo=None, hi=None):
                out = []
                for l in all_lines:
                    if chain is not None and l[21] != chain:
                        continue
                    if lo is not None:
                        try:
                            n = int(l[22:26])
                        except ValueError:
                            continue
                        if not (lo <= n <= hi):
                            continue
                    out.append(l)
                return out

            seg = {rk: sasa_of_lines(lines_for("A", lo, hi)) for rk, (lo, hi) in ranges.items()}
            ag = {oc: sasa_of_lines(lines_for(oc)) for oc in other}

            # in-complex per-residue SASA
            res_full = freesasa.calc(freesasa.Structure(full)).residueAreas()
            cx_region = {rk: 0.0 for rk in ranges}
            cx_ag = {oc: 0.0 for oc in other}
            for chname, per_res in res_full.items():
                for rid_s, ra in per_res.items():
                    rid = int(rid_s)
                    if chname == "A":
                        for rk, (lo, hi) in ranges.items():
                            if lo <= rid <= hi:
                                cx_region[rk] += ra.total
                    else:
                        cx_ag[chname] = cx_ag.get(chname, 0.0) + ra.total
            bsa = {}
            for rk in ranges:
                bsa[region_names[rk]] = round(seg[rk] - cx_region[rk], 1)
            for oc in other:
                bsa[f"AG_{oc}"] = round(ag[oc] - cx_ag.get(oc, 0.0), 1)
            out["sasa"] = {
                "complex_total": round(tot_complex, 1),
                "alone": {region_names[k]: round(v, 1) for k, v in seg.items()},
                "alone_antigen": {oc: round(v, 1) for oc, v in ag.items()},
                "bsa_by_region": bsa,
                "bsa_total_approx": round(sum(bsa.values()) / 2, 1),
                "probe": "freesasa default algorithm, heavy atoms only",
            }
    except Exception as e:
        out["sasa_error"] = f"{type(e).__name__}: {e}"

    return out

def main():
    pairs = sorted(p for p in PRED.iterdir() if p.is_dir())
    all_out = []
    for p in pairs:
        try:
            r = analyze_pair(p)
        except Exception as e:
            r = {"pair_id": p.name, "status": f"error: {type(e).__name__}: {e}"}
        if r:
            all_out.append(r)
            (p / "analysis.json").write_text(json.dumps(r, indent=2) + "\n")
            print(f"{r['pair_id']}: {r.get('status')}", flush=True)
    (RESULTS / "pair_analysis.json").write_text(json.dumps(all_out, indent=2) + "\n")

    rows = []
    for r in all_out:
        if r.get("status") != "ok":
            rows.append({"pair_id": r["pair_id"], "status": r.get("status")})
            continue
        row = {"pair_id": r["pair_id"], "construct": r["construct"], "target": r["target"], "status": "ok"}
        row.update({f"conf_{k}": v for k, v in r["confidence"].items()})
        row.update({f"plddt_{k}": v for k, v in r["mean_plddt_by_region"].items()})
        for key, v in r["contacts"].items():
            k2 = key.replace("|", "_")
            row[f"ct_{k2}"] = v["contacts_4.5A"]
            row[f"mindist_{k2}"] = v["min_dist"]
        row["clashes_lt_2.5A"] = sum(r["clashes_lt_2.5A"].values())
        row.update({f"intra_{k}": v for k, v in r["intra_tandem"].items()})
        for d, ags in r["head_target_mapping"].items():
            row[f"maps_{d}"] = ",".join(ags) if ags else "none"
        for k, v in (r.get("sasa", {}).get("bsa_by_region") or {}).items():
            row[f"bsa_{k}"] = v
        row["bsa_total"] = r.get("sasa", {}).get("bsa_total_approx")
        rows.append(row)
    if rows:
        keys = []
        for row in rows:
            for k in row:
                if k not in keys:
                    keys.append(k)
        with open(RESULTS / "metrics.csv", "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=keys)
            w.writeheader()
            w.writerows(rows)
    print(f"wrote pair_analysis.json + metrics.csv ({len(rows)} pairs)")

if __name__ == "__main__":
    main()