#!/usr/bin/env python
"""Prepare PPIFlow inputs: framework PDB (3EAK A 1-127 with CDR-span residues removed)
and per-target antigen PDBs (single antigen chain per run, hotspots encoded by B-factor? No -
hotspots passed via --specified_hotspots string). Also parent controls for evaluation."""
import json, hashlib
from pathlib import Path
from Bio.PDB import PDBParser, PDBIO, Select

TASK = Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design")
RUN = TASK / "run_001_ppiflow_antibmpnn_boltz2"
PREP = RUN / "shared/prep"
GEN = RUN / "wfA/generation_inputs"
GEN.mkdir(parents=True, exist_ok=True)

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()

parser = PDBParser(QUIET=True)

# Framework: 3EAK chain A, drop CDR spans 26-35, 55-60, 102-117 -> gaps where virtual CDRs get inserted
CDR = set(range(26,36)) | set(range(55,61)) | set(range(102,118))
s = parser.get_structure("s", PREP / "scaffold_3eakA.pdb")
class DropCDR(Select):
    def accept_residue(self, res):
        return res.id[0] == " " and res.id[1] not in CDR
io = PDBIO(); io.set_structure(s)
io.save(str(GEN / "framework_3eakA_nocdr.pdb"), DropCDR())
kept = [r.id[1] for r in s[0]["A"] if r.id[0]==" " and r.id[1] not in CDR]
assert len(kept) == 95, len(kept)

# Antigens: single-chain files for PPIFlow runs
# HA: 5VLI chain B (hotspots 521/545/552)
ha = parser.get_structure("ha", PREP / "ag_ha_5vli_AB.pdb")
class OnlyB(Select):
    def accept_chain(self, c): return c.id == "B"
io.set_structure(ha); io.save(str(GEN / "ag_ha_5vli_B.pdb"), OnlyB())
# RSV run 1: 7LUC chain A (hotspot A305) + we also need B nearby for context? PPIFlow takes ONE antigen chain.
# Interprotomer site: A305 (protomer A) and B456 (protomer B). Two single-chain runs cover each anchor.
# But single-chain runs lose the interprotomer context. Alternative: relabel A->A keep only A+B and pass antigen_chain 'AB'? Code: chain_str_to_int per char of antigen_chain string; _merge_pdb_files keeps chains matching the antigen_chain STRING as single char. So only one chain char. => single chain per run. Confirmed.
rsv = parser.get_structure("rsv", PREP / "ag_rsv_7luc_ABC.pdb")
class OnlyA(Select):
    def accept_chain(self, c): return c.id == "A"
io.set_structure(rsv); io.save(str(GEN / "ag_rsv_7luc_A.pdb"), OnlyA())
class OnlyB7(Select):
    def accept_chain(self, c): return c.id == "B"
io.set_structure(rsv); io.save(str(GEN / "ag_rsv_7luc_B.pdb"), OnlyB7())

# Parent (wild-type) complexes for controls: scaffold as chain A + antigen chain B
# HA parent complex: scaffold + 5VLI B (unposed - energy on separate structures comes later via same protocol as candidates)
manifest = {
    "framework_input": {"path": "wfA/generation_inputs/framework_3eakA_nocdr.pdb", "sha256": sha(GEN/"framework_3eakA_nocdr.pdb"),
                        "residues_kept": 95, "note": "3EAK chain A 1-127 minus CDR spans 26-35/55-60/102-117; PPIFlow inserts virtual CDRs at these gaps"},
    "antigen_inputs": {
        "HA_5vli_chainB": {"path": "wfA/generation_inputs/ag_ha_5vli_B.pdb", "sha256": sha(GEN/"ag_ha_5vli_B.pdb"), "hotspots": ["B521","B545","B552"]},
        "RSV_7luc_chainA": {"path": "wfA/generation_inputs/ag_rsv_7luc_A.pdb", "sha256": sha(GEN/"ag_rsv_7luc_A.pdb"), "hotspots": ["A305"]},
        "RSV_7luc_chainB": {"path": "wfA/generation_inputs/ag_rsv_7luc_B.pdb", "sha256": sha(GEN/"ag_rsv_7luc_B.pdb"), "hotspots": ["B456"]},
    },
    "interprotomer_note": "PPIFlow accepts one antigen chain per run; the 7LUC site III interprotomer anchors A305 and B456 are addressed by two separate runs (chain A and chain B). Each run conditions on one protomer; the two-protomer face is approximated by union of the two run families. This limitation is declared.",
}
(GEN / "generation_inputs_manifest.json").write_text(json.dumps(manifest, indent=2))
print(json.dumps({k: (v if isinstance(v, str) else "ok") for k, v in {"framework": "ok", "ha": "ok", "rsvA": "ok", "rsvB": "ok"}.items()}))
print("framework residues kept:", len(kept))
print(json.dumps({k: v["sha256"][:12] for k, v in [("framework", manifest["framework_input"])] + list(manifest["antigen_inputs"].items())}))
