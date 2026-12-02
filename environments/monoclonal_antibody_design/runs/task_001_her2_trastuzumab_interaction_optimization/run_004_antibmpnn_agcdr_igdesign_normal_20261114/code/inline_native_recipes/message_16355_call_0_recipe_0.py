import json, os

ENV = "/home/boltzmann10/new_agent_scienence_env"  # placeholder fix below
ENV = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
TASK = "task_001_her2_trastuzumab_interaction_optimization"

INPUTS = os.path.join(ENV, "src", TASK, "run_001_antibmpnn_matched", "inputs")
HASHES = {
 "1n8z.pdb": "ed934d36503335c6764b08880f9e50933d99eb13b9bf145339cfcaee150eb21e",
 "1n8z_sequence_report.txt": "fc45edce9d6f35cf93ecff58102b8f836b1c80b20b08c6388a11dbfddf072e6f",
 "antibody_fv.pdb": "1866856a37221fc8dc59f29d7f075714acde9d1fe1523e5038077f4c249b492c",
 "antigen_her2.pdb": "66863dac0dbd4f6e6d9739eeacc5abfd5baab736ddd52df8b99f319c706cbe92",
 "complex_fv_her2.pdb": "4e774d2a59edbe1e9dbfcf88e15a0a483b7021d46b1a31f5cf171e09cbfc5ac9",
 "crystal_contacts.csv": "75d3f880bc3592df62eb89ae79c89da2fe9e3c70f1164234281f005773e24bcd",
 "reference_sequences.json": "7a32d7d9db34a9a2f1bb3f873096eb9327af27359469de01729321524da880ba",
}

INPUT_TABLE = """| Input | Source | Path (run_001 inputs/) | Format | Availability | Validation | Preparation | Consuming stage |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Reference complex | PDB 1N8Z | 1n8z.pdb | PDB, sha256 ed934d36... | downloaded + verified | COMPND/DBREF/SSBOND checked; A=VL+CL 214aa, B=VH+CH1 220aa, C=HER2 581/607 modeled | none (kept as deposited) | S1-S4 |
| Fv+HER2 complex | derived | complex_fv_her2.pdb | PDB H=VH1-120, L=VL1-107, A=HER2 1-581 renumbered | prepared | chain lengths verified 120/107/581; no insertion codes | crop VH/VL from Fab, renumber 1-N sequential | S1 (AntiBMPNN), S3 (Prodigy ref) |
| Antibody Fv | derived | antibody_fv.pdb | PDB chains H,L | prepared | as above | crop from Fab | S2 (agcdr_diff) only |
| HER2 antigen | derived | antigen_her2.pdb | PDB chain A 581 res | prepared | as above | crop from Fab complex | S2/S3 (Boltz2 payloads) |
| Reference VH/VL | trastuzumab consensus | reference_sequences.json | JSON | verified | 100% identity to 1N8Z B[1:120]/A[1:107] | none | S3/S4 |
| Crystal contacts | derived | crystal_contacts.csv | CSV | prepared | 26 Ab contact residues, 16 HER2 epitope residues | <6 A any-heavy-atom map | S4 (epitope retention) |
| Published REF15 endpoints | benchmark md | ../../../../benchmark/monoclonal_antibody_design/<task>.md | md table | read-only comparator | per-run logs provenance | none (comparison only) | S5 benchmark comparison |
| Ab-SELDON released control sequences | Zenodo 15803983 (4.1 GB) | not retrieved | tar.gz | UNAVAILABLE | NEEDS_INPUT: archive too large for this session budget; published endpoint sequences (FINAL_001_..._div6_000024 / _ran4_000015) not staged | none | comparison controls (unmet) |
"""

PLAN_TABLE = """| run_id | objective | ordered tools (source) | inputs / dependencies | constraint & benchmark coverage | resources | readiness | selection |
| --- | --- | --- | --- | --- | --- | --- | --- |
| run_001_antibmpnn_matched | Reference-guided CDR-sequence optimization of trastuzumab Fv on the fixed 1N8Z backbone+epitope | AntiBMPNN (boltzmann) -> Boltz2 complex prediction (boltzmann) x9 -> local contact/clash/epitope analysis -> Prodigy (boltzmann) -> Antibody_Prediction properties (boltzmann) | complex_fv_her2.pdb | framework+CL/CH1 protected; CDR-only edits; matched reference/candidate protocol; REF15 non-comparability documented | platform GPU; local CPU analysis | ready | SELECTED: fixed-backbone CDR redesign keeps native pose (matched conditions); lowest risk |
| run_002_agcdr_backbone | CDR backbone + sequence resampling via AgCDR-Diff | agcdr_diff (boltzmann) -> AntiBMPNN -> Boltz2 -> analysis | antibody_fv.pdb + antigen_her2.pdb | same constraints | platform GPU | ready but not selected | not_selected: sampled backbones depart from the native pose; violates matched-conditions for interaction deltas |
| run_003_igdesign_inverse_fold | Complex-conditioned inverse folding (IgDesign) | igdesign (boltzmann) -> Boltz2 -> analysis | complex with heavy=B, light=A, antigen=C layout | zero-based CDR windows need IgDesign-specific chain layout | platform GPU | blocked | not_run: requires B/A/C chain layout with zero-based CDR positions; configuration risk without platform docs; run_001 route achieves the objective with native-layout inputs |"""

WF1 = f"""# Workflow: run_001_antibmpnn_matched

**Task:** {TASK} — HER2/trastuzumab reference-guided interaction optimization
**Objective:** Generate trastuzumab-derived CDR variants on the fixed 1N8Z Fv backbone, evaluate reference and all candidates under matched conditions, return a ranked shortlist.
**Status:** in execution

## Input readiness

{INPUT_TABLE}

## Design-scope declaration (before generation)

- Editable: CDR residues only, on chains H and L of complex_fv_her2.pdb:
  - VH: Kabat H1 31-35, H2 50-65, H3 95-102 (positions 1-based on H chain as renumbered)
  - VL: Kabat L1 24-34, L2 50-56, L3 89-97
- Protected: all framework positions (VH 1-30, 36-49, 66-94, 103-120; VL 1-23, 35-49, 57-88, 98-107), the intradomain disulfides (VH C22-C96, VL C23-C88), VH/VL pairing, HER2 chain A (unchanged), and the reference epitope (16 HER2 residues listed in crystal_contacts.csv).
- Published optimized sequences (Ab-SELDON endpoints) are comparison controls only, never returned as new designs.

## Stages

- S1 Design: AntiBMPNN on complex_fv_her2.pdb, chains [H, L], residue_positions_to_design H "31-35,50-65,95-102", L "24-34,50-56,89-97", generation_count 40.
- S2 Verify edit mask: position-by-position diff vs reference; framework byte-identical; then dedupe identical CDR sets.
- S3 Matched complex prediction: Boltz2 Protein_Sequences [HER2, VH', VL'] one job per unique candidate + reference job [HER2, VH, VL] (first-versus-rest pairing per product contract). Structure extraction, contact/clash metrics from the top model of each.
- S4 Local interface analysis: contacts (<6 A CA-CA and any-heavy-atom), interface H-bond proxy, epitope-retention fraction vs crystal_contacts.csv, CDR-local pLDDT from Boltz2 confidence; Prodigy on the 8 top-ranked structures (platform); property table (Antibody_Prediction Thermal_Stability_ESM + Solubility_ESM) on the shortlist.
- S5 Benchmark comparison: new scores vs published REF15 endpoints; comparability decision per metric.

## Tool-priority record

Boltzmann-first per monoclonal.md: AntiBMPNN (design), Boltz2 (complex), Prodigy (affinity proxy), Antibody_Prediction (properties) are all boltzmann source; local contact/clash analysis is open-source Python (no Boltzmann tool for arbitrary contact maps on PDBs was identified in the toolbox module).

## Reproduction steps

1. `python3 code/stage0_fetch_verify.py` (fetch 1N8Z, verify, split)
2. AntiBMPNN submit/poll/download (job map in inputs/job_map.json)
3. `python3 code/stage2_verify_mask.py`
4. Boltz2 submissions (one per candidate) + reference job; job map appended
5. `python3 code/stage4_analysis.py`
6. Prodigy + Antibody_Prediction submissions
7. `python3 code/stage5_compile.py` -> results bundle

Config: `../../../../configs/{TASK}/run_001_antibmpnn_matched.json`
Overall designed workflows for this task: 3 (run_001 selected+executing; run_002 not_selected; run_003 blocked/not_run).
"""

WF2 = f"""# Workflow: run_002_agcdr_backbone

**Task:** {TASK}
**Objective:** CDR backbone + sequence resampling of trastuzumab Fv against HER2 using AgCDR-Diff, evaluated under the same matched protocol.
**Status:** not_selected

## Why not executed

The AgCDR-Diff contract requires antibody and antigen PDBs already positioned in one frame (it samples CDR geometry around the complex context). run_002's scientific purpose was CDR-backbone diversification; however, sampled backbones alter CDR geometry away from the crystallized pose, and the task requires matched reference/candidate conditions with the reference binding region retained (task Evaluation Metrics: "Binding-region retention ... Explain any material change in binding orientation"). Backbone-resampled candidates would make interaction deltas dominated by pose/backbone change rather than sequence effects, undermining the matched comparison the benchmark requires. run_001 (fixed-backbone CDR redesign) achieves the objective with the native pose retained.

Missing prerequisites: none — inputs antibody_fv.pdb and antigen_her2.pdb are staged and verified (hashes in run_001 config).
Alternatives considered: running agcdr_diff with num_samples 5-10 then evaluating; rejected for the matched-conditions reason above.
What would permit execution: an explicit request for backbone-diversified candidates where pose change is the scientific question, or a benchmark metric defined on backbone-resampled populations.
Resources: platform GPU, 1 job + evaluation jobs.

Config: `../../../../configs/{TASK}/run_002_agcdr_backbone.json`
"""

WF3 = f"""# Workflow: run_003_igdesign_inverse_fold

**Task:** {TASK}
**Objective:** Complex-conditioned inverse folding of CDRs with IgDesign on the 1N8Z complex layout.
**Status:** not_run (blocked on configuration, not selected)

## Why not executed

The platform igdesign contract requires a complex PDB with heavy chain B, light chain A and antigen chain C, with fixed zero-based CDR position sets; chains must cover the configured positions and no automatic remapping/reannotation is performed. Our verified complex uses H/L/A identifiers with 1-based Kabat CDR windows. Using this tool without its platform-side CDR configuration would risk redesigning the wrong residues (skill-recorded failure mode: unshifted/mistyped offsets silently design the wrong positions). No published mapping between this task's Kabat windows and the platform igdesign fixed position sets is available in this session, so the required payload cannot be validated against the contract. run_001 achieves the objective through AntiBMPNN with explicit position ranges.

What would permit execution: the platform igdesign CDR configuration (fixed position sets on B/A/C layout) or a verified conversion record.
Resources: platform GPU, 1 job + evaluation jobs.

Config: `../../../../configs/{TASK}/run_003_igdesign_inverse_fold.json`
"""

for run, wf in (("run_001_antibmpnn_matched", WF1), ("run_002_agcdr_backbone", WF2), ("run_003_igdesign_inverse_fold", WF3)):
    d = os.path.join(ENV, "src", TASK, run)
    os.makedirs(d, exist_ok=True)
    for sub in ("code", "inputs", "logs"):
        os.makedirs(os.path.join(d, sub), exist_ok=True)
    with open(os.path.join(d, "workflow.md"), "w") as f:
        f.write(wf)
    print("wrote", os.path.join(d, "workflow.md"))
