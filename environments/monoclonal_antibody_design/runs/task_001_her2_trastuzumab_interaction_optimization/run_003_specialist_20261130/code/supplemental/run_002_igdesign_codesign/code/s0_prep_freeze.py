"""S0: freeze inputs, verify chain layout, declare mask (a), write prep manifest.

Outputs (ledger-root relative, under run_002_igdesign_codesign/inputs/):
  prep_manifest.json     - input hash manifest + chain/residue map + verification record
  1n8z_bac_complex.pdb   - byte-identical copy of the pinned 1n8z.pdb (already B=heavy,A=light,C=HER2)
  mask_declaration.json  - mask (a) in namespace 1n8z_deposited_sequential + IgDesign var-domain index map
"""
import hashlib, json, shutil, sys, os
from pathlib import Path

RUN = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution/run_002_igdesign_codesign")
ENV = Path("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design")
SRC_PDB = ENV / "src/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched/inputs/1n8z.pdb"
DOSSIER = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/task_001_her2_trastuzumab_interaction_optimization/dossier/derived")
TASK = ENV / "tasks/monoclonal_antibody_design/task_001_her2_trastuzumab_interaction_optimization.md"
REFMD = ENV / "benchmark/monoclonal_antibody_design/task_001_her2_trastuzumab_interaction_optimization/reference.md"
COMPARISON = ENV / "benchmark/monoclonal_antibody_design/task_001_her2_trastuzumab_interaction_optimization/comparison.md"

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()

annot = json.load(open(RUN / "inputs/s0_annot_probe_v2_result.json"))
analysis = json.load(open(DOSSIER / "1n8z_analysis.json"))
cdr = json.load(open(DOSSIER / "cdr_summary.json"))

# --- verify pinned source hash ---
src_sha = sha(SRC_PDB)
assert src_sha == "ed934d36503335c6764b08880f9e50933d99eb13b9bf145339cfcaee150eb21e", src_sha

# --- byte-identical BAC complex copy (source already B/A/C; verified by annotator + analysis) ---
dst = RUN / "inputs/1n8z_bac_complex.pdb"
shutil.copyfile(SRC_PDB, dst)
assert sha(dst) == src_sha

# --- chain layout verification from the pinned file ---
chains = {}
cur = None
for line in open(SRC_PDB):
    if line.startswith("ATOM"):
        cid = line[21]; resnum = int(line[22:26]); icode = line[26]
        if icode != " ":
            raise SystemExit("insertion code encountered; mapping would need adjustment")
        chains.setdefault(cid, {}).setdefault(resnum, line[17:20].strip())
layout = {c: {"n_res": len(r), "first": min(r), "last": max(r)} for c, r in chains.items()}
assert layout["B"]["n_res"] == 220 and layout["A"]["n_res"] == 214 and layout["C"]["n_res"] == 581, layout

REF_VH = "EVQLVESGGGLVQPGGSLRLSCAASGFNIKDTYIHWVRQAPGKGLEWVARIYPTNGYTRYADSVKGRFTISADTSKNTAYLQMNSLRAEDTAVYYCSRWGGDGFYAMDYWGQGTLVTVSS"
REF_VL = "DIQMTQSPSSLSASVGDRVTITCRASQDVNTAVAWYQQKPGKAPKLLIYSASFLYSGVPSRFSGSRSGTDFTLTISSLQPEDFATYYCQQHYTTPPTFGQGTKVEIK"
aa3 = {"ALA":"A","ARG":"R","ASN":"N","ASP":"D","CYS":"C","GLN":"Q","GLU":"E","GLY":"G","HIS":"H","ILE":"I","LEU":"L","LYS":"K","MET":"M","PHE":"F","PRO":"P","SER":"S","THR":"T","TRP":"W","TYR":"Y","VAL":"V"}
seqB = "".join(aa3[chains["B"][i]] for i in range(1, 121))
seqA = "".join(aa3[chains["A"][i]] for i in range(1, 108))
assert seqB == REF_VH, "VH mismatch vs AG-003 reference"
assert seqA == REF_VL, "VL mismatch vs AG-003 reference"

# --- mask (a) declaration ---
mask = {
    "namespace": "1n8z_deposited_sequential",
    "numbering_note": "1N8Z deposited sequential numbering: VH chain B 1-220 (variable 1-120), VL chain A 1-214 (variable 1-107), HER2 chain C SEQRES 1-607 (581 modelled). All chains start at 1, no insertion codes. IgDesign variable-domain 0-based index = deposited_number - 1 for both Fv chains (verified: ANARCI fwr1 starts at deposited 1 for both).",
    "editable": {
        "VH_chain_B": {"ranges_deposited_1based": [[26, 33], [51, 58], [97, 109]], "n_positions": 29,
                       "igdesign_var_idx0": [[25, 32], [50, 57], [96, 108]]},
        "VL_chain_A": {"ranges_deposited_1based": [[27, 32], [50, 52], [89, 97]], "n_positions": 18,
                       "igdesign_var_idx0": [[26, 31], [49, 51], [88, 96]]},
    },
    "protected": {
        "everything_outside_editable": True,
        "disulfide_cys_deposited": {"VH_chain_B": [22, 96], "VL_chain_A": [23, 88]},
        "conserved_trp_deposited": {"VH_chain_B": [36, 110], "VL_chain_A": [35, 98]},
        "entire_antigen_chain_C": True,
        "reference_wt_contact_positions_left_fixed_deposited": {"VH_chain_B": [50, 59], "VL_chain_A": [49, 53]},
    },
    "forbidden_mask_b_note": "run_001 mask (b) H31-35/50-65/95-102, L24-34/50-56/89-97 permanently banned: exposes VH 96 disulfide Cys and edits 21 IMGT-framework positions (AG-007).",
    "anarci_imgt_crosscheck": {"VH": annot["chains"]["B"]["var_idx0_cdr_windows"], "VL": annot["chains"]["A"]["var_idx0_cdr_windows"],
                               "mask_positions_in_framework": [m for c in ("B", "A") for m in annot["chains"][c]["mask_positions"] if m["imgt_cdr"] == "FRAMEWORK"],
                               "dossier_cdr_summary_sha256": sha(DOSSIER / "cdr_summary.json")},
    "reference_sequences": {"VH_120": REF_VH, "VL_107": REF_VL},
}
assert mask["anarci_imgt_crosscheck"]["mask_positions_in_framework"] == []
json.dump(mask, open(RUN / "inputs/mask_declaration.json", "w"), indent=2)

manifest = {
    "stage": "S0_prep_freeze", "run_id": "run_002_igdesign_codesign", "task_id": "task_001_her2_trastuzumab_interaction_optimization",
    "namespace": "1n8z_deposited_sequential",
    "frozen_inputs": {
        "task_md": {"path": str(TASK), "sha256": sha(TASK)},
        "benchmark_reference_md": {"path": str(REFMD), "sha256": sha(REFMD)},
        "benchmark_comparison_md": {"path": str(COMPARISON), "sha256": sha(COMPARISON)},
        "1n8z_deposited_pdb": {"path": str(SRC_PDB), "sha256": src_sha},
        "1n8z_bac_complex_copy": {"path": str(dst), "sha256": sha(dst), "note": "byte-identical copy; source layout already heavy=B, light=A, antigen=C per platform contract; no relabel needed (verified)"},
        "cdr_summary_json": {"path": str(DOSSIER / "cdr_summary.json"), "sha256": sha(DOSSIER / "cdr_summary.json")},
        "1n8z_analysis_json": {"path": str(DOSSIER / "1n8z_analysis.json"), "sha256": sha(DOSSIER / "1n8z_analysis.json")},
        "mask_declaration": {"path": str(RUN / "inputs/mask_declaration.json"), "sha256": sha(RUN / "inputs/mask_declaration.json")},
        "s0_annotation_probe": {"path": str(RUN / "inputs/s0_annot_probe_v2_result.json"), "sha256": sha(RUN / "inputs/s0_annot_probe_v2_result.json")},
    },
    "chain_layout_deposited": layout,
    "chain_roles": {"B": "trastuzumab Fab heavy (variable 1-120, constant 121-220)", "A": "trastuzumab Fab light/kappa (variable 1-107, constant 108-214)", "C": "HER2 ECD (SEQRES 1-607 = UniProt P04626 23-629; 581 modelled)"},
    "deposited_to_prepared_residue_map": {
        "HER2_C_modelled_gaps_deposited": [[102, 110], [303, 305], [361, 364], [581, 590]],
        "HER2_C_modelled_count": 581, "gaps_intersect_epitope": False,
        "HER2_uniprot_conversion": "deposited + 22 (annotation only, never scoring)",
        "Fv_chains": "B 1-120 / A 1-107 complete, no gaps; IgDesign var idx0 = deposited - 1",
        "igdesign_variable_domain_truncation": {"B": "full 220 -> var 120 (fwr1..fwr4)", "A": "full 214 -> var 107"},
    },
    "reference_sequences_verified": {"VH_120": REF_VH, "VL_107": REF_VL, "source": "read from pinned PDB; byte-identical to AG-003 strings"},
    "crystal_epitope_targets": {
        "her2_5A_19": analysis["contacts_5A"]["HER2_residues"],
        "antibody_5A_21": analysis["contacts_5A"]["antibody_residues"],
        "n_contact_pairs_5A": analysis["contacts_5A"]["n_pairs"],
        "source_rule": "any-heavy-atom distance < 5.0 A, computed from 1N8Z deposited coordinates (dossier)",
    },
    "run_id_slot_verification": {"slot": "run_002_igdesign_codesign", "env_tree_state_at_population": "src/ and results/ held empty scaffold dirs only (created 2026-11-23 11:47, zero files); configs/ held none; ledger required outputs bound to this slot", "run_001_preserved": True},
    "decisions_frozen": "plan.json frozen_decisions D0-D7; plan_sha256 2d53c9e9554be4bc8e8fe2fe024cee6ed03354faf67bd397cafa4f758897289e",
}
json.dump(manifest, open(RUN / "inputs/prep_manifest.json", "w"), indent=2)
print(json.dumps({"ok": True, "src_sha": src_sha, "mask_positions": 47, "layout": layout}))
