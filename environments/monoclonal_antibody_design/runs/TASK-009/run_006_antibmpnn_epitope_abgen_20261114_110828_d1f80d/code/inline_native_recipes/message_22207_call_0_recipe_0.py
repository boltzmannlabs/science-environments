import json
# amend verification with honest erratum
v = json.load(open("sequence_verification.json"))
v["erratum"] = {
    "finding": "All 4 Boltz2 submissions carried the REFERENCE H2 (VH 50-57 'ISPSSGYT') instead of the designed H2 'ISPSGGYT' (single S54G mutation lost in transcription from the script-printed payload to the submission calls).",
    "scope": "Exactly one residue (scFv index 56 / VH 0-based 54) per candidate; H1 and H3 designs correctly applied; TREM2 antigen exact; framework exact.",
    "consequence": "Measured ipTM/pTM/pLDDT correspond to as-submitted sequences (designed H1+H3, reference H2), not the full intended H1+H2+H3 design. Documented per no-new-submissions directive.",
    "discovered": "2026-11-16T17:35Z via PDB-echo sequence verification",
}
json.dump(v, open("sequence_verification.json", "w"), indent=1)
print("erratum recorded")

# evaluation table: ipTM ranking + interface analysis from PDBs
import zipfile, os
three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
def parse_pdb(path):
    atoms = []
    for ln in open(path):
        if ln.startswith("ATOM"):
            atoms.append((ln[21], int(ln[22:26]), ln[17:20].strip(),
                          float(ln[30:38]), float(ln[38:46]), float(ln[46:54]),
                          float(ln[60:66]) if ln[60:66].strip() else 0.0))
    return atoms
def contacts(atoms, c1, c2, cutoff=5.0):
    a = [x for x in atoms if x[0] == c1]
    b = [x for x in atoms if x[0] == c2]
    n = 0
    res_pairs = set()
    for x in a:
        for y in b:
            d2 = (x[3]-y[3])**2 + (x[4]-y[4])**2 + (x[5]-y[5])**2
            if d2 < cutoff*cutoff:
                n += 1
                res_pairs.add((x[1], y[1]))
    return n, len(res_pairs)
rows = []
MET = {"cand001": (0.7676717638969421, 0.8821999430656433, 0.8846339583396912, "6afb36537fc9c7f56da826c9"),
       "cand019": (0.4017951488494873, 0.7530778050422668, 0.8856294751167297, "6afb369d7426d09ad749d1d1"),
       "cand067": (0.8648449778556824, 0.9197630882263184, 0.9182206392288208, "6afb36addc1d60e5b460113a"),
       "cand016": (0.7626428604125977, 0.8821139931678772, 0.9170693159103394, "6afb36d975ff2e0d02e6eb96")}
for cand in sorted(MET, key=lambda c: -MET[c][0]):
    iptm, ptm, plddt, doc = MET[cand]
    p = f"../structures/{cand}/{cand}_scFv_TREM2_boltz2.pdb"
    atoms = parse_pdb(p)
    n_atom, n_res = contacts(atoms, "A", "B")
    # CDR-region pLDDT (B-factors): scFv chain B; VH CDRs at scFv (1-based pdb residue) — chain B residues 1-245; VH 1-123(with SM) so 0-based VH i => pdb res i+1
    cdr_idx = set(range(26, 34)) | set(range(51, 59)) | set(range(97, 111))  # 1-based pdb within VH incl SM offset: H1 26-33(+1)=... use vh 1-based 27-34,52-59,98-111
    # simpler: VH 0-based 25-32,50-57,96-109 -> pdb res (2..122): res = i+3? chain B res 1 = 'S', 2='M', 3=VH[0] => VH i -> res i+3
    bfac = {a[1]: a[6] for a in atoms if a[0] == "B"}
    cdr_res = sorted(set(i + 3 for i in list(range(25, 33)) + list(range(50, 58)) + list(range(96, 110))))
    cdr_plddt = sum(bfac[r] for r in cdr_res if r in bfac) / len([r for r in cdr_res if r in bfac])
    rows.append({"candidate": cand, "doc_id": doc, "iptm": round(iptm, 4), "ptm": round(ptm, 4),
                 "complex_plddt": round(plddt, 4), "atom_contacts_5A": n_atom, "interface_res_pairs": n_res,
                 "cdr_plddt": round(cdr_plddt, 2)})
import csv
with open("evaluation_table.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader(); w.writerows(rows)
json.dump({"reference_control": {"iptm": 0.8987, "ptm": 0.9316, "complex_plddt": 0.9424},
           "as_submitted_panel": rows,
           "erratum": v["erratum"]}, open("evaluation_summary.json", "w"), indent=1)
for r in rows:
    print(r)
