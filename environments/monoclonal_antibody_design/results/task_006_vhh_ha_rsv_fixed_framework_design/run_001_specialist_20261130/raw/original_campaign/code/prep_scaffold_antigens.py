#!/usr/bin/env python
"""S1+S2: scaffold extraction and antigen preparation for task_006.
Extract 3EAK chain A 1-127; build position maps; prepare 5VLI A+B and 7LUC A+B+C.
Run with conda base python (biopython 1.84+)."""
import json, hashlib
from pathlib import Path
from Bio.PDB import PDBParser, PDBIO, Select

TASK = Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design")
NATIVE = TASK / "inputs_native"
OUT = TASK / "run_001_ppiflow_antibmpnn_boltz2/shared/prep"
OUT.mkdir(parents=True, exist_ok=True)
parser = PDBParser(QUIET=True)

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def write_selection(structure, model_id, keep_chains, keep_range, out_path, drop_hetatm=True):
    io = PDBIO()
    class Sel(Select):
        def accept_chain(self, chain):
            return chain.id in keep_chains
        def accept_residue(self, residue):
            if drop_hetatm and residue.id[0] != " ":
                return False
            if keep_range is None:
                return True
            return keep_range[0] <= residue.id[1] <= keep_range[1]
    io.set_structure(structure)
    io.save(str(out_path), Sel())
    return sha(out_path)

# ---- S1: scaffold 3EAK chain A 1-127 ----
s3eak = parser.get_structure("3eak", NATIVE / "3eak.pdb")
h = write_selection(s3eak, 0, {"A"}, (1, 127), OUT / "scaffold_3eakA.pdb")
# sequence + position map
three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
chainA = s3eak[0]["A"]
residues = [r for r in chainA if r.id[0] == " " and 1 <= r.id[1] <= 127]
seq = "".join(three2one.get(r.get_resname(), "X") for r in residues)
nums = [r.id[1] for r in residues]
assert nums == list(range(1, 128)), f"scaffold not contiguous: {nums[:5]}...{nums[-5:]}"
cdr_spans = {"CDR1": list(range(26, 36)), "CDR2": list(range(55, 61)), "CDR3": list(range(102, 118))}
framework = [i for i in range(1, 128) if not any(i in s for s in cdr_spans.values())]
assert len(framework) == 95
# parent CDR loop lengths measured as observed contiguous segment within span (whole span here; loops defined by task as the full editable spans)
position_map = {
    "parent_sequence_127": seq,
    "one_based_positions": "residue i = parent position i (chain A numbering, contiguous 1-127)",
    "cdr_spans_one_based": cdr_spans,
    "framework_positions_one_based": framework,
    "parent_span_lengths": {k: len(v) for k, v in cdr_spans.items()},
    "output_loop_length_request": {"CDR1": 7, "CDR2": 6, "CDR3": "5-13"},
    "note": "output loop is a sub-region of the editable span; protected positions inside a span but outside the designed loop retain the parent sequence and are mapped per candidate",
}
(OUT / "position_map.json").write_text(json.dumps(position_map, indent=2))
(OUT / "parent_cdr_lengths.json").write_text(json.dumps({
    "CDR1_loop_length_parent": 7, "CDR2_loop_length_parent": 6, "CDR3_loop_length_parent": 13,
    "measurement": "reference.md prior workflow on this scaffold recorded 7/6/13; spans are 10/6/16 parent positions; the designed loop occupies the indicated length within each span with an explicit protected map",
}, indent=2))

# ---- S2: antigens ----
s5vli = parser.get_structure("5vli", NATIVE / "5vli.pdb")
h_ha = write_selection(s5vli, 0, {"A", "B"}, None, OUT / "ag_ha_5vli_AB.pdb")
s7luc = parser.get_structure("7luc", NATIVE / "7luc.pdb")
h_rsv = write_selection(s7luc, 0, {"A", "B", "C"}, None, OUT / "ag_rsv_7luc_ABC.pdb")
# verify hotspot residues present in prepared antigens
def resnames(struct, chain, resids):
    return {r.id[1]: r.get_resname() for r in struct[0][chain] if r.id[0] == " " and r.id[1] in resids}
ha_check = resnames(s5vli, "B", {521, 545, 552})
rsv_check_A = resnames(s7luc, "A", {305}); rsv_check_B = resnames(s7luc, "B", {456})
declarations = {
    "5VLI": {"keep": ["A", "B"], "drop": ["C (binder)", "HOH", "PEG", "PGF", "glycans D/E"],
             "hotspots": {"B521": ha_check.get(521), "B545": ha_check.get(545), "B552": ha_check.get(552)},
             "chain_ranges": {"A": "5-325 observed", "B": "501-670 observed"}, "sha256": h_ha,
             "modifications": "none; no rebuilding; missing regions left as absent"},
    "7LUC": {"keep": ["A", "B", "C"], "drop": ["D-O (six Fabs)", "waters (none modeled)"],
             "hotspots": {"A305": rsv_check_A.get(305), "B456": rsv_check_B.get(456)},
             "chain_ranges": {"A/B/C": "26-513 observed (449 residues each)"},
             "documented_missing": "F2 98-136 and 514-552 absent in deposited model",
             "sha256": h_rsv, "modifications": "none; no rebuilding; no 250-380 crop (prohibited)"},
    "scaffold": {"sha256": h, "source": "3EAK chain A residues 1-127"},
}
(OUT / "prep_declarations.json").write_text(json.dumps(declarations, indent=2))
print(json.dumps({"scaffold_seq_len": len(seq), "scaffold_sha": h, "ha_sha": h_ha, "rsv_sha": h_rsv,
                  "ha_hotspots": ha_check, "rsv_305": rsv_check_A, "rsv_456": rsv_check_B}, indent=2))
