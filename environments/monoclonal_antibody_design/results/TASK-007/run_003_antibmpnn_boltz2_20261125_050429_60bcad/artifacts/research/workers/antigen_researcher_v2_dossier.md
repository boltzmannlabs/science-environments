# Antigen Researcher v2 — Dossier: task_007_huj3_gp120_fixed_framework_design

Worker: antigen-researcher-v2 (leaf, research only; no scientific execution performed)
Run: 20261124_144106_4b9a2f | Phase: research
Task root: /home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/

Verified input hashes (independent recomputation, this worker):
- inputs/7ri1.pdb — sha256 cec0def9febf98a82ec12b7df0fb6ee818c522784e47dcfc45ce79029a5eabf1 (matches MAIN-verified value)
- Supplied 121-aa humanized huJ3 parent (bare string) — sha256 ce830e00d9e6a76c1cffa87f4b1665ee8e654672d23029f604edc132044b5797 (matches MAIN-verified value)

All numeric statements below were verified directly against the on-disk PDB coordinates and the pre-fetched RCSB/UniProt/PubMed records in .execution/research/sources/ (no new retrieval needed). Measurement classes are labeled: [S] source-reported, [A] artifact-observed, [I] interpretation.

---

## 1. 7RI1 identity / construct confirmation

### 1.1 Entry-level facts
- PDB 7RI1: X-ray diffraction, resolution 2.55 Å (range 46.20–2.55 Å), Rfree 0.225 (test set 5.1%, n=1316), Rwork reported in REMARK 3 bins; synchrotron APS 22-BM, data collected 2011-06-24. [A: inputs/7ri1.pdb REMARK 2/3/200; rcsb_7ri1_entry.json]
- Primary citation: Zhou T. et al., "Structural basis for llama nanobody recognition and neutralization of HIV-1 at the CD4-binding site", Structure 30:862-875.e4 (2022), PubMed 35413243, DOI 10.1016/j.str.2022.03.012. The paper reports crystal structures of four llama nanobodies (J3, A12, C8, D7) with HIV-1 gp120 core; J3 targets the CD4-binding site and mimics binding to the prefusion-closed trimer at the primary CD4 site plus a secondary quaternary site. [S: pubmed_35413243_abstract.txt]
- Assembly in the asymmetric unit as deposited: gp120 core (chain A) + J3 VHH (chain B). [A]

### 1.2 Chain A — HIV-1 C1086 gp120 core construct
- DBREF: chain A author residues 44–492 ↔ UniProt R4GRV3 (gp120 C1086) resnum 1–355. [A: DBREF line]
- Entity 1 (polymer entity 1, chain A): 382-aa construct, expressed in HEK 293F, gene source HIV-1 (taxid 11676), strain context C1086-derived clones (UniProt C6G099 traces to the CAPRISA 1086 acute-infection clone set; R4GRV3 is the expressed core variant). [S: rcsb_7ri1_polymer_entity_1.json; uniprot_C6G099.txt]
- SEQRES chain A = 382 residues = 347 observed + 35 in-SEQRES-but-unmodeled (REMARK 465: tag 20–44, 317–320, insertion codes 459A–459F). Arithmetic closes exactly; no other unmodeled SEQRES residues. [A, computed]
- Observed author numbering: 45–492 in ten contiguous segments: 45–124, 198–300, 321–354, 356–399, 403–459, 464–492 plus single-residue segments at 355 (unobserved — see below). Numbering-only skips absent from SEQRES entirely (construct deletions, see 1.3). [A, computed]

Missing residues / gaps — inventory and cause [A, computed from REMARK 465 + SEQRES + coordinates]:

| Author range | Status | Cause / class | Min heavy-atom distance to chain B (VHH) |
|---|---|---|---|
| 20–44 (25 res) | in SEQRES, unmodeled | N-terminal expression tag (SEQADV: EXPRESSION TAG) | 25.2 Å (first observed res 45) |
| 125–197 (73 numbering pos) | NOT in SEQRES | V1/V2 loop replaced by truncation stump (construct deletion) | 6.1 Å (flank pair A124/A198) |
| 301–316 (16 numbering pos) | NOT in SEQRES | V4 loop truncation stump (construct deletion) | 26.6 Å (flank pair A300/A321) |
| 317–320 (4 res) | in SEQRES, unmodeled | flexible/disordered (REMARK 465) | 31.6 Å (flank pair A316/A321) |
| 355 (1 numbering pos) | NOT in SEQRES | single-position construct deletion | 25 Å-class (per-residue not at interface; segment boundary) |
| 400–402 (3 numbering pos) | NOT in SEQRES | construct deletion (V5-region) | not interface-adjacent |
| 459A–459F (6 res, insertion codes) | in SEQRES, unmodeled | flexible/disordered insertion (REMARK 465) | **4.9 Å (A458 flank — borders the VHH epitope)** |
| 460–463 (4 numbering pos) | NOT in SEQRES | construct deletion | not interface-adjacent |

- Key point for the task: the only unresolved gap near the binding region is 459A–459F; its observed flank A458 sits 4.9 Å from chain B and A458 is part of the ≤5 Å interface set. All other gaps are either expression tag, loop stumps absent from the construct, or disordered segments far (>25 Å) from the VHH. [A, computed]
- Interface (chain A residues with any heavy atom ≤5.0 Å of chain B): 27 residues — N280, A281, K282, T283 (loop D), S365, G366, G367, D368, E370, I371 (CD4-binding loop), N425, M426, W427, Q428, E429, V430, G431, R432 (β20–β21 region), L455, R456, D457, G458, R469, G473, D474, M475, R476 (V5/glycan-proximal region). This is the canonical CD4bs epitope, matching the paper's J3 CD4bs description. [A, computed; S: abstract]
- Glycosylation: 7 ordered NAG residues observed on chain A (single GlcNAc moieties; no extended glycan chains modeled). RCSB instance features annotate N-linked sites (label_seq_id 142, 149, 170, 184, 197, … truncated in fetched copy); UniProt C6G099/GlyCosmos annotates 10 N-linked sites for the full gp160. Coordinate-observed count (7) ≠ site count (10): partial glycan order is expected at 2.55 Å. [A: coordinates; S: instance/entity JSON, UniProt]
- Sequence conflicts: 51 SEQADV CONFLICT entries vs R4GRV3 (e.g., A63K, A85V, A87G, A102E, A114Q, …) plus the 25 EXPRESSION TAG entries. The crystallized construct sequence (SEQRES) is a C1086-lineage clone that differs from the R4GRV3 reference sequence; RCSB entity reports 51 conflicts, 3 insertions. The SEQRES construct sequence is the authoritative in-structure sequence for any calculation; do not substitute R4GRV3 or C6G099 residue identities. [A: SEQADV; S: entity JSON]

### 1.3 Chain B — llama J3 VHH (template), NOT the design parent
- Entity 2: 130-aa construct, gene source Lama glama (taxid 9844), expressed in HEK 293F. SEQRES: EVQLVESGGGLVQAGGFLRLSCELRGSIFNQYAMAWFRQAPGKEREFVAGMGAVPHYGEFVKGRFTISRDNAKSTVYLQMSSLKPEDTAIYFCARSKSTYISYNSNGYDYWGRGTQVTVSSAAAHHHHHH — i.e., llama J3 VHH body 1–122 (with linker alanine A122) + AAAHHHHHH tag 123–130. DBREF chain B is a PDB self-reference (no UniProt). [S: rcsb_7ri1_polymer_entity_2.json; A: SEQRES/DBREF]
- Observed: residues 1–122; tag 123–130 unmodeled (REMARK 465). Side chains complete — no missing heavy atoms in any observed chain B residue. Intradomain disulfide Cys22–Cys93 present (SG–SG 2.06 Å). No glycosylation (VHH). 5 sulfate ions near chain B are crystallization additives, not interface participants at the epitope core. [A, computed]
- Chain B interface (≤5 Å to gp120): positions 29–33 (CDR1), 52–56, 69 (framework/CDR2 region), 97–106, 108 (CDR3) — the paratope is dominated by CDR1 29–33 and CDR3 97–106. [A, computed]

### 1.4 CRITICAL DISTINCTION — llama J3 (chain B) vs supplied humanized parent
Quantified from .execution/research/sources/parent_vs_7ri1_chainB_alignment.json (re-verified by this worker against the PDB SEQRES and the supplied parent):
- Supplied parent: 121 aa. Deposited chain B full construct: 130 aa (incl. trailing A + AAAHHHHHH); observed VHH body: 122 aa.
- Alignment within 1–121: NO insertions/deletions; 14 substitutions (parent→deposited): P14A, S17F, A23E, A24L, S25R, S72A, N74S, N81S, R84K, A85P, V90I, Y92F, Q113R, L116Q; plus one insert_in_deposited: A at deposited position 122 (tag linker remnant, outside the 121-aa parent).
- Ungapped identity over 1–121: 107/121 = 88.4%. [computed]
- CDR1 analysis segment 26–33 (GSIFNQYA): 100% identical between parent and deposited chain B. Full CDR3 analysis segment 94–110 (ARSKSTYISYNSNGYDY): 100% identical. All 14 substitution positions lie outside both design masks and outside the protected CDR3 core 98–100. [computed]
- None of the 14 substitution positions is in the ≤5 Å interface set; none is within 8.0 Å of gp120 (nearest framework substitution is >8 Å from any gp120 heavy atom). [computed]
- Consequence: chain B is a valid structural TEMPLATE for the parent fold (same CDR backbones, framework-only sequence differences, all distal to the antigen interface), but its SEQUENCE must never be used as the design parent, output parent reference, or descriptor-calculation parent. The design parent is exclusively the supplied 121-aa humanized sequence (hash above).

---

## 2. Sequence-matched parent model strategy (recommendation; no execution)

Task constraint (task definition, line 28): "Build or validate a sequence-matched parent structure, then freeze it as the canonical backbone before design." MAIN owns execution; this section names requirements, inputs, expected artifacts and validity checks.

### Option A (RECOMMENDED, primary): experimental-template mutation of 7RI1 chain B to the parent sequence
- Basis: chain B is the experimentally determined (2.55 Å) J3 fold in the antigen-bound conformation; CDR segments are sequence-identical to the parent; all 14 differences are framework positions remote (>8 Å) from the interface; backbone transfer is therefore sequence-consistent with the task's "canonical backbone".
- Requirements: (1) extract chain B, residues 1–121 only (drop A122 and the unmodeled 123–130 tag; tag is absent from coordinates anyway); (2) mutate the 14 framework positions to the parent identities (P14, S17, A23, A24, S25, S72, N74, N81, R84, A85, V90, Y92, Q113, L116 — parent numbering); (3) rebuild only the mutated side chains, keep the backbone and all non-mutated side chains fixed; (4) retain the Cys22–Cys93 disulfide; (5) strip crystallization additives (SO4, waters) unless needed downstream; (6) renumber/verify 1–121 one-based matching parent numbering.
- Inputs: inputs/7ri1.pdb (hash cec0def9…); supplied parent sequence (hash ce830e00…); alignment JSON.
- Expected artifacts (under MAIN's execution tree, e.g. 08_results or preparation dir): parent_model.pdb (121 residues, sequence exactly = parent); residue map parent_pos↔model_pos; preparation notes incl. the 14 mutations and template provenance; sha256 of the model file; declaration that backbone coordinates outside mutated side chains are unchanged from 7RI1 chain B.
- Validity checks (record all as input-validity evidence before freezing):
  1. Sequence-match: extract one-letter sequence from the model → must equal the supplied 121-aa parent byte-for-byte (sha256 ce830e00d9e6a76c1cffa87f4b1665ee8e654672d23029f604edc132044b5797).
  2. Length/residue count = 121; no gaps, no altloc ambiguity unresolved, no insertion codes in the model numbering.
  3. Numbering map is 1:1 (parent pos i == model pos i for i in 1..121), because parent↔chainB has no indels in 1–121.
  4. Mask mapping onto the model: CDR1 mask 26–33; CDR3 edit mask {97, 101, 103, 104, 105, 106}; protected CDR3 positions 98–100; fixed CDR3 positions 94–96, 102, 107–110 — all map to the same one-based numbers in the model.
  5. Coordinate preservation: framework backbone unchanged vs template (e.g., 0.0 Å CA RMSD outside mutated residues for a pure side-chain mutation, or a declared small relaxation with per-region RMSD recorded); disulfide SG–SG ≈ 2.0 Å intact.
  6. Freeze: write-once artifact + sha256 recorded in MAIN's manifest; all downstream candidate/parent comparisons reference this hash.
- Caveats: 14 rebuilt side chains introduce local, non-interface uncertainty; the crystal conformation is antigen-bound and packed (chain B mean B-factor 43.1 Å² vs chain A 53.3 Å²); the model is the J3 fold in the 7RI1 crystal setting, not a solution ensemble. These caveats do not affect the sequence-derived physicochemical descriptors (PD1/PD2/PD3) the task evaluates, but must be recorded with the frozen model.

### Option B (fallback / cross-check): independent structure prediction of the parent sequence
- Predict the supplied 121-aa sequence de novo (environment tooling as MAIN selects; benchmark reference records Boltz-2-class predictions with parent pLDDT ≈ 94 in the historical run).
- Pros: sequence match by construction; no side-chain rebuilding.
- Cons: predicted CDR backbones (especially CDR3) may deviate from the experimentally observed J3 loops; loses the direct experimental anchoring of the paratope conformation; consumes an execution step; "canonical backbone" is then a prediction, not an experimental template.
- Use: secondary/cross-validation of Option A, or primary only if MAIN finds Option A's mutation step unavailable. Record which option produced the frozen backbone and its provenance either way.

### Freeze protocol (both options)
Before any CDR design: (i) finalize model artifact; (ii) run validity checks 1–5 above; (iii) record sha256 + provenance (option, template/PDB ID or predictor+version, date); (iv) mark read-only/frozen in MAIN's manifest; (v) only then run CDR1/CDR3 configurations. Any later change to the parent model invalidates candidate comparisons and requires explicit re-freeze.

---

## 3. Antigen-construct numbering consistency notes (for parent and candidate calculations)

1. Parent/candidate sequence space is one-based 1–121 on the supplied humanized sequence. CDR1 analysis segment = 26–33; full CDR3 analysis segment = 94–110; designable CDR3 positions = 97, 101, 103–106; protected = 98–100 (STY); fixed = 94–96, 102, 107–110. Never renumber to IMGT/Kabat or to chain B's 1–122.
2. Antigen (chain A) uses author numbering 45–492 mapped by DBREF to R4GRV3 1–355. Do not mix with mmCIF label_seq_id (entity numbering 1–382; e.g., N-glycosylation features reported at label_seq_id 142/149/170/184/197…). Any residue map handed to MAIN must state which numbering it carries. [A]
3. Missing-residue treatment (record once, reuse verbatim for parent and candidates): expression tag 20–44 unmodeled; 317–320 and 459A–459F in-construct unmodeled (459A–F borders the epitope: flank A458 is 4.9 Å from the VHH); 125–197, 301–316, 355, 400–402, 460–463 are construct deletions absent from SEQRES; 7 ordered single NAG on chain A. Do not build/model any missing antigen residues for this task; keep native coordinates as-is. [A]
4. The three evaluated properties (residue-volume descriptor, hydrophilicity descriptor, net charge at declared pH) are sequence-derived and therefore unaffected by antigen gaps; the gap record matters only if structure-based steps (e.g., complex modeling, interface checks) are later added, and for honest reporting of the epitope context. [I]
5. Construct sequence authority: use SEQRES/coordinates of 7RI1 chain A as the in-structure antigen sequence; R4GRV3 (51 SEQADV conflicts) and UniProt C6G099 (different 1086-clone compilation, 849-aa gp160) are references, not substitutes. [A/S]

---

## 4. Uncertainties and gaps

- Exact C1086 sub-clone identity of the crystallized chain A construct is not pinned to a single GenBank accession in the fetched records (51 conflicts vs R4GRV3; UniProt C6G099 aggregates multiple 1086 clones). Immaterial to the sequence-derived task endpoints; recorded for provenance. [S]
- 459A–F and 317–320 are unmodeled flexible segments; their conformation near the epitope is unknown (459A–F flank at 4.9 Å). [A]
- Glycan order is partial (7 of ≥10 annotated sites show ordered NAG); glycan-adjacent epitope edges (e.g., near N425/N463-class sites) may be under-represented. [A/S]
- Parent-model strategy (Option A vs B) is a recommendation; MAIN executes and records the actual choice, tool and version. No modeling was run by this worker. [I]
- Historical benchmark reference.md documents a prior workflow's descriptor values and Boltz-2 scores; it is context for method continuity only and was not used to justify any finding here. [S]

## 5. Sources

- /home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/inputs/7ri1.pdb (sha256 cec0def9febf98a82ec12b7df0fb6ee818c522784e47dcfc45ce79029a5eabf1)
- .execution/research/sources/: rcsb_7ri1_entry.json; rcsb_7ri1_polymer_entity_1.json; rcsb_7ri1_polymer_entity_2.json; rcsb_7ri1_instance_authA.json; rcsb_7ri1_instance_authB.json; uniprot_C6G099.txt; pubmed_35413243_abstract.txt; parent_vs_7ri1_chainB_alignment.json (all under the task root; RCSB/UniProt/PubMed retrieved pre-fetch by MAIN)
- /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_007_huj3_gp120_fixed_framework_design.md
- /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_007_huj3_gp120_fixed_framework_design/reference.md
- /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/MODELS_AND_TOOLS.md; status.md; README/ENVIRONMENT_SPEC (referenced)
