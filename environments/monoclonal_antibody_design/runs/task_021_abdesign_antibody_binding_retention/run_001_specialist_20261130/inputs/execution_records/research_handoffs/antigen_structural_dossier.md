# task_021 antigen / structural context dossier (ORIGINAL AbDesign release only)

Research-only. Worker: antigen-researcher-v2. task_id=task_021_abdesign_antibody_binding_retention,
run root=run_001_subagent_20261129T105945Z, subagent run id=sa-0-1257b66f.
No label values (mutant ELISA absorbance / same-plate parent-normalized ratios) were downloaded,
computed, printed or joined. Scope is the ORIGINAL AbDesign (mAbs 2025, doi 10.1080/19420862.2025.2567319,
PMC12520099, provider https://naturalantibody.com/ab-design/) ONLY. AbDesign 2.0
(https://naturalantibody.com/ab-design2, pembrolizumab-only, different mutations/measurements) is excluded.

## Identity (supported)
- Antigen target: human PD-1, gene PDCD1, UniProt Q15116 (PDCD1_HUMAN), "Programmed cell death protein 1",
  Homo sapiens, 288 aa, entry v209 / sequence v3; first public 1997-11-01, last annotation update 2026-11-04.
  [uniprot_PDCD1_Q15116.json]
- Assay antigen (paper Table 2): "Human PD-1 His-tag Recombinant Protein", Invitrogen Cat# A42533.
  [PMC12520099.txt L436-437]
- Crystallographic antigens: 5GGS entity 3 = "Programmed cell death protein 1", 123 aa, Homo sapiens;
  6XKR entity 3 = "Programmed cell death protein 1", 141 aa, Homo sapiens. These are the crystallographic
  PD-1 constructs, NOT the assay reagent. Table 1 lists antigen length 113 for both PD1 PDBs.
  [rcsb_5GGS_entity3.json, rcsb_6XKR_entity3.json, PMC12520099.txt L276-291]

## Crystallographic constructs (supported; experimental)
- 5GGS: X-ray diffraction, 1.997 A combined resolution (paper Table 1: 1.99 A); title "PD-1 in complex with
  pembrolizumab Fab". Entities: 1 heavy chain (232 aa, Homo sapiens), 2 light chain (218 aa), 3 PD-1 (123 aa).
  Two assemblies (1, 2). Deposit 2016-06-16, revision 2024-11-13. [rcsb_5GGS_entry.json, rcsb_5GGS_entity{1,2,3}.json]
- 6XKR: X-ray diffraction, 2.59 A; title "Structure of Sasanlimab Fab in complex with PD-1". Entities:
  1 Sasanlimab Fab Heavy chain (231 aa), 2 Sasanlimab Fab Light chain (220 aa), 3 PD-1 (141 aa); one
  non-polymer entity (4). One assembly (1). Deposit 2020-06-27, revision 2024-10-30.
  [rcsb_6XKR_entry.json, rcsb_6XKR_entity{1,2,3}.json]
- Parent mapping: pembrolizumab <-> 5GGS, sasanlimab <-> 6XKR; separate parent groups. [task file + PDB titles]

## Assay vs crystallographic construct (supported distinction; uncertainty on exact construct equivalence)
- Assay: full human IgG1 (VH+VL inserts in pQMCF bi-cistronic vector with human IgG1 constant region and human
  kappa light-chain constant region; all light chains kappa), produced in CHOEBNALT-1E9 cells, purified on
  Mag Sepharose PrismA; ELISA on recombinant human PD-1 His-tag protein A42533 coated at 1 ug/mL.
  [PMC12520099.txt L401-409, L436-437]
- Crystallography: Fab fragments (pembrolizumab Fab / sasanlimab Fab) with a PD-1 ectodomain construct;
  Fab + PD-1, not IgG1, and no His-tag reagent asserted. The paper does not establish sequence identity
  between the A42533 assay antigen and the crystallographic PD-1 constructs. Treat as distinct constructs;
  do not assume residue-for-residue equivalence. [RCSB entries + paper Table 2]
- Structural preparation (paper Methods): PDB models cleaned (hydrogens and alt-locs removed, renumber 1..n),
  antibody chains trimmed to variable regions with RIOT, heavy/light/antigen triplets manually selected.
  Two preparation tracks: 'conformation' (most-common side-chain replacement) and 'abb2' (ABodyBuilder2 WT +
  per-position mutant, merged with clean structure, OpenMM/AMBER14 minimization, pdbfixer clash repair,
  framework alignment of predicted antibody onto crystal antigen). Native WT crystal, ABB2-refined WT and
  ABB2-generated WT are also retained as distinct variants. [PMC12520099.txt L443-477]
  Implication for MAIN: use one preparation track at a time and record which; never feed assay-format IgG1
  construct assumptions into a Fab-based structure scoring track.

## Panel composition (source-reported)
- Table 1: PD1 / 5ggs = 51 CDR-H3 mutations, HCDR3 length 13, resolution 1.99 A, antigen length 113;
  PD1 / 6xkr = 43 CDR-H3 mutations, HCDR3 length 10, resolution 2.59 A, antigen length 113.
  [PMC12520099.txt L276-291]
- Whole database: 14 complexes, two antibodies per antigen, 658 CDR-H3 single-point mutants + 14 WT
  (one WT/parental control per complex) = 672 variants; 7 plates of 96 variants; mutations restricted to
  CDR-H3 positions within 4.5 A (heavy-atom) of antigen; cysteine excluded; sampling not exhaustive and
  unequal across amino acids. WT/parent control is measured on the same plate as its mutants.
  [PMC12520099.txt L249, L255, L397-399, L557]
- Label definition (not values): each mutant absorbance normalized to same-plate WT absorbance -> ratio
  >1 stronger, <1 weaker; the paper calls this 'binding retainment'. These are relative ELISA readouts,
  not Kd and not thermodynamic ddG. Sign reversal vs ddG: for correlations the AbDesign sign is reversed
  so lower ELISA ratio = loss of binding. [PMC12520099.txt L441, L632, L732]
- Reference benchmark prose (cross-target, NOT PD-1 parent-specific): ML models (DSMBind,
  Binding-DDG-predictor, RDE-PPI) Spearman ~0.0-0.1; FoldX Pearson ~0.3-0.5. Do not use as PD-1 thresholds.
  [benchmark reference.md + PMC12520099.txt L712]

## Source record retrievability / sufficiency (feasibility)
- Provider original page reachable HTTP 200; 'Download' links to public Google Drive folder
  https://drive.google.com/drive/folders/1vF568s3Ge-fCQ-8-oAJIEH3BLr3O3k6H (HTTP 200). Folder page
  exposes file names datasets_mut.csv, datasets_wt.csv, LICENSE.txt; per-file export not performed here
  (label-bearing data held out from this worker).
  [provider_ab-design.html, provider_drive_folder.html]
- Provider schema (original release) is sufficient for parent-specific single-point HCDR3 scoring: record
  fields include index, original_id, dataset, pdb_name, method, affinity, affinity_type (ELISA/ddG),
  mutation_chain_id, orig_residue, mutation_pos, mutation_pos_imgt, mutation_pos_imgt_wt, new_residue,
  mutated_pdb_name, mutated_pdb_name_imgt, orig_antigen/heavy/light chain IDs, antigen_sequence,
  heavy/light sequences (full and variable), CDR1/2/3, variable start/end, IMGT<->residue maps.
  Filter contract: dataset == 'AbDesign' AND pdb_name in {5GGS, 6XKR}. WT controls are a separate
  file (datasets_wt.csv) / separate records and must stay outside mutant correlations.
  [provider_ab-design.txt L119-358]
- Because the ORIGINAL release puts WT and mutant records in separate files and carries IMGT/residue maps
  and per-record chain IDs, it supports matched-parent, single-point HCDR3 scoring with paired VH/VL and
  same-plate WT normalization, PROVIDED MAIN obtains the two CSVs under label-isolation controls. This
  worker did not retrieve those CSVs and therefore does not assert their row counts or any label values.

## Gaps / uncertainties affecting stages
- WT control counts per parent not asserted from primary records beyond 'one WT per complex' (paper);
  no numeric label values available to this worker by design.
- No primary statement of sequence identity between A42533 assay antigen and crystallographic PD-1
  constructs; handle as separate constructs.
- AbDesign 2.0 explicitly excluded: pembrolizumab-only, 576 unique point mutations + developability
  profiles, different mutations and measurements. Do not substitute.
- Provider CSV row inventory and per-parent mutant counts must be verified by the execution owner when
  retrieving the data under the label-isolation gate; this research step stops at schema/retrievability.
