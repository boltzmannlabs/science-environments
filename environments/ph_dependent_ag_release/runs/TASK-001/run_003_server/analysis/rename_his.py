
from pathlib import Path

def rename_his_tautomer(input_pdb, output_pdb, target):
    """
    Rename His atoms to the target tautomer.
    target: "HID" or "HIE"
    HID atoms: N, H, CA, HA, CB, HB2, HB3, CG1, HG11, HG12, ND1, NE1, CE1, CD2, HE2, O, C
    HIE atoms: N, H, CA, HA, CB, HB2, HB3, CG, ND1, NE2, CE1, CD2, HE1, O, C
    """
    lines = Path(input_pdb).read_text().splitlines()
    # Current atom names in the repaired PDB (HIE format):
    # N, H, CA, HA, CB, HB2, HB3, CG, ND1, NE2, CE1, CD2, HE1, O, C
    # Target HID: N, H, CA, HA, CB, HB2, HB3, CG1, HG11, HG12, ND1, NE1, CE1, CD2, HE2, O, C
    # Target HIE: N, H, CA, HA, CB, HB2, HB3, CG, ND1, NE2, CE1, CD2, HE1, O, C
    if target == "HID":
        rename_map = {
            "CG": "CG1",
            "NE2": "NE1",
            "HE1": "HE2",
        }
    elif target == "HIE":
        rename_map = {}
    new_lines = []
    for ln in lines:
        if ln.startswith("ATOM") and ln[17:20].strip() == "HIS":
            atom = ln[12:16].strip()
            if atom in rename_map:
                new_atom = rename_map[atom]
                # Replace atom name in the PDB line
                # PDB format: ATOM  serial  name  resName  chainID  resSeq  ...
                # Atom name is at columns 12-16 (0-indexed: 12:16)
                ln = ln[:12] + new_atom.ljust(5) + ln[17:]
        new_lines.append(ln)
    Path(output_pdb).write_text("\n".join(new_lines) + "\n")
    print(f"Wrote {output_pdb} with {target} tautomer")

# Create pH-specific PDBs
rename_his_tautomer("prepared/parent_HL_repaired.pdb", "prepared/parent_ph6.pdb", "HID")
rename_his_tautomer("prepared/parent_HL_repaired.pdb", "prepared/parent_ph8.pdb", "HIE")
rename_his_tautomer("prepared/fixed_HL_repaired_clean.pdb", "prepared/fixed_ph6.pdb", "HID")
rename_his_tautomer("prepared/fixed_HL_repaired_clean.pdb", "prepared/fixed_ph8.pdb", "HIE")
print("All pH-specific PDBs created")
