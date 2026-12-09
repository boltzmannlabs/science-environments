#!/usr/bin/env python3
"""Build pull index + pbcatom pair from a solvated/ion gro file.

Chain blocks in the protein atom block are delimited by residue-number resets
(Boltz-2 cif numbering restarts at 1 per chain; pdb2gmx preserves order).
Block 0 = construct (chain A -> PULL_A); remaining blocks = antigen (-> PULL_B).

Usage: make_index_blocks.py <ions.gro> <out.ndx> <pb.txt> <protein_natoms>
Writes index with [ System ], [ PULL_A ], [ PULL_B ] and pb.txt "P1 P2"
(pbcatom = atom of each group nearest the box center; 1-based indices).
gro atom line layout: resnum 0:5, resname 5:10, x 10:18, y 18:26, z 26:34.
"""
import sys


def parse_gro(path):
    lines = open(path).read().splitlines()
    nat = int(lines[1])
    atoms = []
    for ln in lines[2:2 + nat]:
        resn = int(ln[0:5])
        resname = ln[5:10].strip()
        x, y, z = float(ln[10:18]), float(ln[18:26]), float(ln[26:34])
        atoms.append((resn, resname, x, y, z))
    box = [float(v) for v in lines[-1].split()]
    return atoms, box


def main():
    gro, ndx, pbtxt, pnat = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
    all_atoms, box = parse_gro(gro)
    assert len(all_atoms) >= pnat, f"file has {len(all_atoms)} atoms, expected >= {pnat} protein"
    atoms = all_atoms[:pnat]  # protein block first (solvate/appended solvent after)

    center = [b / 2 for b in box[:3]]

    # split protein block into chains by residue-number reset
    blocks = [[0]]
    for i in range(1, pnat):
        if atoms[i][0] <= atoms[i - 1][0]:
            blocks.append([])
        blocks[-1].append(i)
    blocks = [b for b in blocks if b]
    assert len(blocks) >= 2, f"expected >=2 chain blocks, got {len(blocks)}"

    groupA = blocks[0]
    groupB = [i for b in blocks[1:] for i in b]

    def nearest(idx_list):
        best, bi = 1e18, 0
        for i in idx_list:
            d = sum((atoms[i][1 + k] - center[k]) ** 2 for k in range(3))
            if d < best:
                best, bi = d, i
        return bi + 1  # 1-based

    P1, P2 = nearest(groupA), nearest(groupB)

    def write_group(fh, name, idx0):
        fh.write(f"[ {name} ]\n")
        row = []
        for i in idx0:
            row.append(str(i + 1))
            if len(row) == 15:
                fh.write(" ".join(row) + "\n")
                row = []
        if row:
            fh.write(" ".join(row) + "\n")

    allidx = list(range(len(atoms)))
    with open(ndx, "w") as fh:
        write_group(fh, "System", allidx)
        write_group(fh, "PULL_A", groupA)
        write_group(fh, "PULL_B", groupB)
    with open(pbtxt, "w") as fh:
        fh.write(f"{P1} {P2}\n")
    sizes = [len(blocks[0])] + [sum(len(b) for b in blocks[1:])]
    print(f"chains={len(blocks)} block_sizes={[len(b) for b in blocks]} PULL_A={sizes[0]} PULL_B={sizes[1]} pbcatom={P1},{P2}")


if __name__ == "__main__":
    main()