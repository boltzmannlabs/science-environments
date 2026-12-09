#!/usr/bin/env python3
"""Reusable heavy-atom interface analysis for predicted antibody-antigen complexes.

Computes per-domain contact counts (< cutoff Å), interface residue counts and mean
pLDDT for scFv and antigen chains. Domain assignment uses residue ranges declared
in a JSON manifest (default: single-chain whole-complex mode).

Usage:
    python analyze_interface.py <complex.pdb> [--cutoff 4.5] [--chains A,B]
                                [--domain-map domains.json] [--out out.json]

domains.json: {"chain": [[start_res, end_res, "DomainName"], ...]} (1-indexed,
resSeq from the PDB). Without a map, contacts are reported per chain pair.
"""
import argparse
import json
import math
import sys


def parse_pdb(path):
    atoms = []  # (chain, resseq, name, x, y, z, bfactor)
    for line in open(path):
        if line.startswith(("ATOM", "HETATM")):
            try:
                atoms.append((
                    line[21],
                    int(line[22:26]),
                    line[12:16].strip(),
                    float(line[30:38]),
                    float(line[38:46]),
                    float(line[46:54]),
                    float(line[60:66]) if line[60:66].strip() else 0.0,
                ))
            except ValueError:
                continue
    return atoms


def domain_of(chain, resseq, domain_map):
    for start, end, name in domain_map.get(chain, []):
        if start <= resseq <= end:
            return name
    return f"{chain}_other"


def analyze(complex_pdb, cutoff=4.5, chains=None, domain_map=None):
    atoms = parse_pdb(complex_pdb)
    cutoff2 = cutoff * cutoff
    domain_map = domain_map or {}

    contact_pairs = {}   # (domainA, domainB) -> count
    interface_res = set()
    plddt = {}

    # bucket atoms by chain
    by_chain = {}
    for a in atoms:
        by_chain.setdefault(a[0], []).append(a)

    if chains:
        sel = set(chains)
    else:
        sel = set(by_chain)

    for ca in sel:
        for cb in sel:
            if ca >= cb:
                continue
            for (chainA, resA, nameA, xA, yA, zA, bA) in by_chain.get(ca, []):
                for (chainB, resB, nameB, xB, yB, zB, bB) in by_chain.get(cb, []):
                    dx, dy, dz = xA - xB, yA - yB, zA - zB
                    if dx * dx + dy * dy + dz * dz <= cutoff2:
                        dA = domain_of(ca, resA, domain_map)
                        dB = domain_of(cb, resB, domain_map)
                        key = tuple(sorted((dA, dB)))
                        contact_pairs[key] = contact_pairs.get(key, 0) + 1
                        interface_res.add((ca, resA))
                        interface_res.add((cb, resB))

    # mean pLDDT per chain
    for c, lst in by_chain.items():
        if lst:
            plddt[c] = sum(a[6] for a in lst) / len(lst)

    return {
        "contact_counts": {f"{k[0]}__{k[1]}": v for k, v in sorted(contact_pairs.items())},
        "interface_residues": len(interface_res),
        "mean_plddt_by_chain": {c: round(v, 2) for c, v in sorted(plddt.items())},
        "cutoff_angstrom": cutoff,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("complex_pdb")
    ap.add_argument("--cutoff", type=float, default=4.5)
    ap.add_argument("--chains", default=None, help="comma-separated chains to consider")
    ap.add_argument("--domain-map", default=None, help="JSON domain map")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    domain_map = json.load(open(args.domain_map)) if args.domain_map else {}
    chains = args.chains.split(",") if args.chains else None
    result = analyze(args.complex_pdb, args.cutoff, chains, domain_map)
    out = json.dumps(result, indent=2)
    if args.out:
        open(args.out, "w").write(out + "\n")
    print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())