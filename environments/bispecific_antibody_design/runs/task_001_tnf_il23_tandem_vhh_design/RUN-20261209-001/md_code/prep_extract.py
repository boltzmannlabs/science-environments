#!/usr/bin/env python3
"""Extract the construct+antigen protein chains from a Boltz-2 complex cif.

Usage: prep_extract.py <pair_id>
Reads : RUN-20261209-001/boltz2_predictions_reused/<pair>/<pair>_model_0.cif
        RUN-20261209-001/code/constructs.json
Writes: RUN-20261209-001/md/<pair>/prep/complex_raw.pdb   (protein ATOM records only,
        chains relabeled A=construct, B(/C)=antigen)
        RUN-20261209-001/md/<pair>/prep/chain_info.json
"""
import json
import sys
import os

import gemmi

RUN = "/home/boltzmann10/new_agent_scienece_env/new_new_sci_env/environments/bispecific_antibody_design/runs/task_001_tnf_il23_tandem_vhh_design/RUN-20261209-001"

AA3to1 = {
    "ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D", "CYS": "C", "GLN": "Q",
    "GLU": "E", "GLY": "G", "HIS": "H", "ILE": "I", "LEU": "L", "LYS": "K",
    "MET": "M", "PHE": "F", "PRO": "P", "SER": "S", "THR": "T", "TRP": "W",
    "TYR": "Y", "VAL": "V", "MSE": "M",
}


def main():
    pair = sys.argv[1]
    cif_path = f"{RUN}/boltz2_predictions_reused/{pair}/{pair}_model_0.cif"
    st = gemmi.read_structure(cif_path)
    model = st[0]

    chains = []  # (orig_chain_name, seq, n_res, resname_first, resnum_min, resnum_max)
    for ch in model:
        seq = ""
        resnums = []
        for res in ch:
            aa = AA3to1.get(res.name)
            if aa is None:
                continue  # skip waters/ligands/glycans/non-standard
            seq += aa
            resnums.append(res.seqid.num)
        if not seq:
            continue
        chains.append((ch.name, seq, len(resnums), min(resnums), max(resnums)))

    assert chains, f"no polymer chains found in {cif_path}"

    cid = pair.split("__")[0]
    cons = json.load(open(f"{RUN}/code/constructs.json"))["constructs"]
    cseq = [c for c in cons if c["construct_id"] == cid][0]["sequence"]
    hits = [c for c in chains if cseq in c[1]]
    assert len(hits) == 1, f"construct {cid} sequence matched {len(hits)} chains: {[c[0] for c in chains]}"
    const = hits[0]
    antigens = [c for c in chains if c[0] != const[0]]
    assert antigens, "no antigen chains found"

    # relabel: A = construct, then B, C... for antigens (keep original ids in json)
    label_map = {"__const__": "A"}
    ordered = [const] + antigens
    labels = ["A", "B", "C", "D", "E"]
    assert len(ordered) <= 5

    outdir = f"{RUN}/md/{pair}/prep"
    os.makedirs(outdir, exist_ok=True)

    serial = 0
    lines = []
    info_chains = []
    for (orig, seq, nres, rmin, rmax), lab in zip(ordered, labels):
        label_map[orig] = lab
        # find the chain object again to write atoms in order
        ch = next(c for c in model if c.name == orig)
        atoms_written = 0
        for res in ch:
            if res.name not in AA3to1:
                continue
            for atom in res:
                serial += 1
                aname = atom.name
                elem = atom.element.name if atom.element else ""
                lines.append(
                    "ATOM  %5d %-4s %3s %s%4d    %8.3f%8.3f%8.3f%6.2f%6.2f          %2s"
                    % (serial % 100000, aname if len(aname) <= 4 else aname[:4],
                       res.name, lab, res.seqid.num,
                       atom.pos.x, atom.pos.y, atom.pos.z,
                       atom.occ, atom.b_iso, elem)
                )
                atoms_written += 1
        info_chains.append({
            "label": lab, "orig_chain": orig, "n_res": nres, "resnum_min": rmin,
            "resnum_max": rmax, "seq_len": len(seq), "seq": seq, "atoms_written": atoms_written,
            "role": "construct" if lab == "A" else "antigen",
        })

    pdb_path = f"{outdir}/complex_raw.pdb"
    with open(pdb_path, "w") as fh:
        fh.write("\n".join(lines) + "\n")
        fh.write("END\n")

    info = {
        "pair": pair, "construct_id": cid, "cif": cif_path,
        "chains": info_chains,
        "n_protein_atoms": len(lines),
        "label_map": label_map,
    }
    with open(f"{outdir}/chain_info.json", "w") as fh:
        json.dump(info, fh, indent=1)
    print(json.dumps(info, indent=1))


if __name__ == "__main__":
    main()