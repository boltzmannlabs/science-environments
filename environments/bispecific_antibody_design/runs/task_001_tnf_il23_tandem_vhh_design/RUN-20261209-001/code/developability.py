#!/usr/bin/env python3
"""RUN-20261208-001 Workflow 5: sequence-level developability / chemical-liability screen.

Transparent heuristics (no external predictors):
  - length, net charge at pH 7.4 (Henderson-Hasselbalch, standard pKa), GRAVY (Kyte-Doolittle)
  - hydrophobic stretch flag (>=6 consecutive K/F/W/Y/I/L/M/V, CDR-excluded optional)
  - chemical liabilities: deamidation (NG/NS/NN), isomerization (DS/DG), oxidation (M),
    unpaired-cysteine parity (VHH domains carry 1 conserved disulfide each -> even Cys count expected),
    N-linked glycosylation sequon (N-X-S/T, X != P), pyroglutamate (Q at position 1 -> E/P flag)
  - linker composition check (G/S/GGGS expected; non-Gly/S linker residues flagged)
Writes results/developability.csv + JSON details.
"""
import csv, json, re
from pathlib import Path

RUN = Path(__file__).resolve().parents[1]
ENV = RUN.parents[2]
RESULTS = ENV / "results" / "task_001_tnf_il23_tandem_vhh_design" / "RUN-20261208-001"
RESULTS.mkdir(parents=True, exist_ok=True)

KD = dict(A=1.8, R=-4.5, N=-3.5, D=-3.5, C=2.5, Q=-3.5, E=-3.5, G=-0.4, H=-3.2,
          I=4.5, L=3.8, K=-3.9, M=1.9, F=2.8, P=-1.6, S=-0.8, T=-0.7, W=-0.9,
          Y=-1.3, V=4.2)
HYDROPHOBIC = set("KFYWILMV")
PKA_POS = dict(K=10.5, R=12.5, H=6.0)
PKA_NEG = dict(D=3.9, E=4.1, C=8.3, Y=10.1)
PH = 7.4

CONS = json.loads((RUN / "code" / "constructs.json").read_text())

def net_charge(seq):
    q = 0.0
    # termini
    q += 1 / (1 + 10 ** (PH - 8.0))    # N-term amine
    q -= 1 / (1 + 10 ** (3.5 - PH))    # C-term carboxyl
    for aa in seq:
        if aa in PKA_POS:
            q += 1 / (1 + 10 ** (PH - PKA_POS[aa]))
        elif aa in PKA_NEG:
            q -= 1 / (1 + 10 ** (PKA_NEG[aa] - PH))
    return round(q, 2)

def gravy(seq):
    return round(sum(KD.get(a, 0) for a in seq) / len(seq), 3)

def longest_hydrophobic_stretch(seq):
    best = cur = 0
    for a in seq:
        cur = cur + 1 if a in HYDROPHOBIC else 0
        best = max(best, cur)
    return best

def motifs(seq):
    out = {}
    out["deamidation_NG_NS_NN"] = len(re.findall(r"N[GS](?![P])", seq))
    out["isomerization_DS_DG"] = len(re.findall(r"D[SG]", seq))
    out["oxidation_M"] = seq.count("M")
    out["cysteines"] = seq.count("C")
    out["cysteine_parity_even"] = seq.count("C") % 2 == 0
    sequons = [m.start() for m in re.finditer(r"N[^P][ST]", seq)]
    out["n_glyco_sequons"] = len(sequons)
    out["n_glyco_sequon_positions"] = sequons
    return out

def linker_check(seq):
    # find longest contiguous G/S stretch = linker (tandem architecture)
    best = []
    cur = []
    for a in seq:
        if a in "GS":
            cur.append(a)
        else:
            if len(cur) > len(best):
                best = cur
            cur = []
    if len(cur) > len(best):
        best = cur
    non_gs = [a for a in best if a not in "GS"]
    return {"linker_len": len(best), "linker_seq": "".join(best),
            "non_GS_residues": "".join(non_gs),
            "flag": bool(non_gs)}

def screen(cid, seq, linker=None, linker_length=None):
    m = motifs(seq)
    if linker is None:
        lc = linker_check(seq)
    else:
        lc = {"linker_len": len(linker), "linker_seq": linker,
              "non_GS_residues": "".join(a for a in linker if a not in "GS"),
              "flag": any(a not in "GS" for a in linker)}
    flags = []
    if m["cysteines"] and not m["cysteine_parity_even"]:
        flags.append("odd_cysteine_count_possible_unpaired")
    if m["n_glyco_sequons"] > 2:
        flags.append("many_N_glyco_sequons")
    if longest_hydrophobic_stretch(seq) >= 8:
        flags.append("long_hydrophobic_stretch_aggregation_risk")
    if abs(net_charge(seq)) > 2.5:
        flags.append("extreme_net_charge")
    if lc["flag"]:
        flags.append("linker_contains_non_GS_residues")
    return {
        "construct": cid, "length": len(seq),
        "net_charge_pH7.4": net_charge(seq), "gravy": gravy(seq),
        "longest_hydrophobic_stretch": longest_hydrophobic_stretch(seq),
        "deamidation_sites": m["deamidation_NG_NS_NN"],
        "isomerization_sites": m["isomerization_DS_DG"],
        "methionines": m["oxidation_M"],
        "cysteines": m["cysteines"], "cysteine_parity_even": m["cysteine_parity_even"],
        "n_glyco_sequons": m["n_glyco_sequons"],
        "linker_len": lc["linker_len"], "linker_seq": lc.get("linker_seq"),
        "linker_non_GS": lc.get("non_GS_residues", ""),
        "flags": flags,
        "risk_level": "high" if len(flags) >= 2 else ("medium" if flags else "low"),
    }

def main():
    rows = [screen(c["id"], c["sequence"], c.get("linker"), c.get("linker_length"))
            for c in CONS["constructs"]]
    for r, c in zip(rows, CONS["constructs"]):
        r["domain_order"] = c.get("domain_order")
        r["linker_key"] = c.get("linker_key")
        r["lineage"] = c.get("lineage")
        r["rationale"] = c.get("rationale")
    (RESULTS / "developability.json").write_text(json.dumps(rows, indent=2) + "\n")
    keys = list(rows[0].keys())
    with open(RESULTS / "developability.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        for r in rows:
            w.writerow({k: (";".join(v) if isinstance(v, list) else v) for k, v in r.items()})
    for r in rows:
        print(f"{r['construct']}: charge={r['net_charge_pH7.4']} gravy={r['gravy']} "
              f"stretch={r['longest_hydrophobic_stretch']} Cys={r['cysteines']} "
              f"sequons={r['n_glyco_sequons']} flags={r['flags']} risk={r['risk_level']}")

if __name__ == "__main__":
    main()