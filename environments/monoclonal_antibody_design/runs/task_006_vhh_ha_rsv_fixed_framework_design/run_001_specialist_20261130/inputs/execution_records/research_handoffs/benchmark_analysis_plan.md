# Benchmark Analysis Plan — task_006_vhh_ha_rsv_fixed_framework_design

**Worker:** monoclonal-benchmark-analyst (leaf, research only; no scientific execution performed)
**Task identity:** task_id=`task_006_vhh_ha_rsv_fixed_framework_design`, run_id=`research_20261124_bridge`, phase=`research`, schema_version=2.0
**Date:** 2026-11-24 (UTC)

**Inputs verified (sha256, frozen contract match):**
- Benchmark reference (primary source): `…/benchmark/monoclonal_antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/reference.md` — `413959f7aee05e54fb522644fa9f25a6f266accafc9068f0779d15779b65946c`
- Task definition: `…/tasks/monoclonal_antibody_design/task_006_vhh_ha_rsv_fixed_framework_design.md` — `74aac68408fa74d057c9a3ad2cf91bbcfaf04c4d93a7c9f79fb5e2b553f09089`
- Environment spec: `…/antibody_design/ENVIRONMENT_SPEC.md` — `13ab42a290732b930361ca5f7c6ab67a81b24a43bb62c10a9130d7d69a4c6e47`

All line references below ("L##") refer to reference.md as hashed above. All quotes are verbatim.

**Scope rule applied throughout:** published population results (reference.md "Published Results", L12–33) and per-candidate workflow results (reference.md "Workflow Results", L35–67) are kept strictly separate, per L37 ("The following values belong to the current HA-targeted VHH workflow and are kept separate from the published observations") and L79 ("Published population summaries remain separate from individual workflow results; retain candidate and population scopes"). No published panel aggregate is ever assigned to a new molecule.

---

## 1. Endpoint table (stable IDs; MAIN completion contract)

| Endpoint ID | Stage | Scientific meaning | Definition / units / direction | Applicable construct | Control / reference | Required data | Calculator (required) | Sampling / aggregation | Uncertainty treatment | Match conditions for valid comparison | Missing-evidence consequence |
|---|---|---|---|---|---|---|---|---|---|---|---|
| EP1 `aggregation-propensity` | stage 4 (aggregation/humanness prediction) | Surface hydrophobic exposure driving nonspecific aggregation | **Published:** SAP, spatial aggregation propensity, lower = favorable (L14). **Workflow:** mean Kyte–Doolittle hydrophobicity over residues with relative exposure >0.3 (Shrake–Rupley), KD units, lower(more negative) = favorable (L43). | Per-candidate assessment structure (relaxed model), whole VHH | Parent scaffold 3EAK scored under the identical implementation; published comparator = filtered designed VHH population vs 1,296 native VHH complexes (RF2-filtered, L33) | Candidate structure coordinates; exposure method + cutoff; residue scope denominator | SAP implementation (SASA method, probe radius, exposure treatment, normalization declared) OR exposure-filtered KD implementation exactly as L43 | Per-candidate scalar; population distribution summaries only for the published side | No cross-method numeric cutoff exists (L73); variability only comparable within one implementation | Same implementation, same exposure treatment, same structure source and residue scope | If SAP definition is not implemented, workflow stays on the KD scale; published SAP distribution is not numerically benchmarked (explicitly permitted by L73, not a failure) |
| EP2 `humanness` | stage 4 | Human-repertoire sequence acceptability | **Published:** OASis Identity; "Relaxed peptide prevalence is **≥10% of subjects**" (L16); higher = more human-like. **Workflow:** fraction of unique whole-VHH 9-mers present in a human-immunoglobulin reference collection (example: 62/113 = 0.5487, 0–1 scale, L45) | Whole-VHH sequence (framework + CDRs); CDR-specific scope where supported | Parent 3EAK sequence under the same 9-mer matching; published controls (random-CDR, 400 therapeutic-CDR in humanized NbBCII10 framework, L16) are **not** reproducible from this task's inputs | VHH sequence; 9-mer window definition; reference collection snapshot identity | OASis (subject-prevalence tables + ≥10% threshold) OR whole-VHH 9-mer presence matching with declared collection snapshot | Per-candidate scalar; published side = 100 designs × 4 campaigns vs 400 controls (population, L16) | Denominator convention differs between methods (unique-9-mer count vs subject prevalence); no cross-method mapping | Same window length, same reference collection, same subject/prevalence rule, same sequence scope (whole-VHH vs CDR-only stated) | Without OASis subject tables, report workflow 0–1 fraction only (L74); OASis numbers not graded |
| EP3 `interface-interaction-energy` | stage 5 (target/decoy assessment) | Strength of antibody–antigen binding interaction | **Published:** Rosetta ddG after FastRelax; "Retain native Rosetta units, score function and partner selections" (L15); more negative = more favorable. **Workflow:** PRODIGY kcal/mol (e.g. HA −12.2, RSV crop −10.8; L46–47) | Complex vs separated partners; HA segment and RSV crop constructs (L67) | Matched-pair internal contrast (+1.4 kcal/mol, L48); published comparator = filtered designed vs native VHH interface populations (L15, L33) | Complex coordinates; partner chain selection; preparation/refinement record; score function + units | Rosetta ddG (FastRelax + declared score function) OR PRODIGY (identical partner selection and service protocol across the panel, L46) | Per-candidate per-target scalar; keep component energies when available | Protocol-sensitive on the Rosetta side; kcal/mol magnitude on the PRODIGY side is a contact-based estimate with model error; cross-method differences are uninterpretable | Identical preparation, partner selections, protocol, units, sign convention (L75) | If Rosetta is unavailable, PRODIGY-only matched contrasts are valid; no Rosetta ddG endpoint is graded |
| EP4 `predicted-cross-target-specificity` | stage 5 | Preference of a candidate for its intended target over decoys | **Published:** normalized pAE-positive fraction matrix; "A positive prediction uses **RF2 pAE <10 Å**; decoy positive fractions are normalized to the intended-target positive fraction" (L17). **Workflow:** two-point energy contrast ΔG(RSV crop) − ΔG(HA), positive favors HA (L48) | Same VHH against HA segment and RSV crop (minimum panel per task def L28: HA cand. vs RSV, RSV cand. vs HA) | Intended-target entry is the normalization anchor; declared decoy panel fixed before results | Per-target predictions for every panel member; classifier definition; normalization denominator | RF2 (fine-tuned, pAE<10 Å classification) for the published definition; PRODIGY matched-pair contrast as the workflow substitute; Boltz-2 PAE only as a labeled substitute predictor | Per-candidate × per-target matrix; normalization = decoy fraction ÷ intended-target fraction; **zero denominator → undefined** (task def L54) | "Stronger than most" (L17) has no numeric acceptance fraction; crop-based contrast misestimates intact-site binding (L67) | Same predictor, same classification threshold, same panel, same normalization rule | Without RF2 pAE-positive fractions over a declared decoy panel, the published specificity endpoint is not computed; the energy contrast stands alone as a pairwise preference |
| EP5 `structure-confidence-joint-filter` (supporting validity, **not** one of the four evaluated properties) | stage 3/5 validity | Prediction confidence in the design pose | RF2: Cα RMSD <2 Å **and** interaction pAE <10 Å jointly; AF3: whole-complex RMSD <5 Å **and** ipTM >0.5 jointly (L23–24, L77) | Confidence construct (note P/F difference at segment position 9, L67) | Published joint rule as a complete rule | Predictor outputs + RMSD alignment definitions | Predictor used must be named; Boltz-2 values (PAE 6.895 Å, ipTM 0.8147, L52–53) are a different predictor and averaging definition | Per-construct | "Separate favorable scores do not establish a complete joint-filter pass" (L77) | Same predictor, construct, atom selection, alignment, PAE averaging | Favorable Boltz-2 numbers do not grade as RF2/AF3 filter passes |

Task-defined inapplicable endpoints: DockQ-style docking accuracy is not an evaluated property here, and reference.md supplies no native/reference complex coordinates for a task-006 candidate, so docking accuracy against a native reference is unavailable; VHH self-RMSD (1.929 Å, L54) is internal consistency, not docking accuracy. Kinetic/experimental affinity, immunogenicity and function are out of scope (computed confidence ≠ measurement).

---

## 2. Property-by-property mapping

### (a) Aggregation propensity — SAP vs exposure-filtered KD hydrophobicity

**Reference definition (published side).** L14: metric "Spatial aggregation propensity, SAP"; outcome "Filtered designed VHHs have a slightly higher SAP distribution than native VHHs."; scope "Extended Data Figure 3c and Methods §6.5. Lower SAP is favorable within the same definition and solvent-exposure treatment."

**Which the reference defines.** The reference defines **SAP as the published benchmark metric** and **exposure-filtered KD as the selected workflow implementation** for the same property. L39: "For aggregation-related surface assessment, this workflow uses **Shrake–Rupley solvent exposure with exposure-filtered Kyte–Doolittle hydrophobicity**." L43 quantifies the workflow convention: "**-1.242** … mean Kyte–Doolittle hydrophobicity over **55/121** VHH residues with relative exposure >0.3, calculated using Shrake–Rupley exposure."

**Thresholds.** None numeric in either scale. The only ordering rule is directional: "Lower SAP is favorable within the same definition and solvent-exposure treatment" (L14). L73 (Evaluation Criteria) explicitly forbids inventing a bridge: "Interpret the workflow value on the KD hydrophobicity scale and the published reference on the SAP scale; retain the separate scales without assigning a cross-method pass cutoff."

**What a workflow SAP/KD score means relative to the published result.** A workflow exposure-filtered KD mean is a *different quantity* from SAP: it is a linear hydrophobicity average over an exposure-selected residue subset (denominator declared, e.g. 55/121), whereas SAP is a spatial, solvent-exposure-weighted aggregation-propensity measure per Methods §6.5 whose implementation parameters (SASA probe radius, exposure definition, atom/residue granularity, normalization) reference.md does not reproduce. Both share only "lower = less aggregation-prone" directionality. Therefore:
- A workflow KD value **cannot** be numerically graded against the published SAP distribution, and no pass cutoff may be assigned (L73).
- A qualitative, same-implementation comparison (candidate vs parent scaffold vs workflow-native controls, all on the KD scale) is valid.
- Direct numerical SAP benchmarking requires actually implementing the SAP definition (L73: "Direct numerical SAP benchmarking requires the SAP definition").

**Comparability boundaries.**
- CAN compare: candidate vs candidate, candidate vs parent 3EAK, all under the same Shrake–Rupley + >0.3 relative-exposure + KD implementation and same structure source; sequence-only KD mean (−0.217, L44) kept separate as a sequence-level descriptor.
- CANNOT compare: workflow KD numbers vs published SAP distribution values; "slightly higher SAP than native" cannot be re-derived or checked from KD scores; no cross-method threshold.

**Required controls.** Parent scaffold 3EAK scored under the identical implementation (structure source, exposure cutoff, residue scope denominator recorded); sequence-only KD reported separately (L44 pattern); declared record of exposure treatment and structure used per L47 of the task definition (aggregation row). If SAP proper is implemented: the published population was RF2-filtered before interface scoring and used 1,296 nonredundant native VHH complexes (L33) — reproducing that population comparison is a population-level act, not a candidate threshold.

**Definitional ambiguity (flagged).** reference.md states SAP scope and outcome but not its implementation parameters (see §4, finding `bench-sap-definition-gap`, severity warning). Consequence: even a workflow that *calls* something "SAP" must document its own SASA/exposure/normalization choices and still cannot claim numeric equivalence to the paper's SAP.

### (b) Humanness — OASis identity vs whole-VHH 9-mer reference matching

**Reference definition (published side).** L16: metric "Humanness, OASis Identity"; outcome "Designed VHHs are more human-like than random-CDR controls and less human-like than therapeutic-CDR controls."; scope "Supplementary Figure 1d and Methods §6.7. Relaxed peptide prevalence is **≥10% of subjects**; the analysis uses **100 designs from each of four campaigns** and **400 therapeutic-CDR controls** in the same humanized framework."

**Exact windows and subject thresholds.**
- Published OASis: peptide windows with a subject-prevalence criterion — a peptide counts only if its prevalence is ≥10% of subjects in the repertoire snapshot ("relaxed" prevalence, L16). reference.md does not state the window length used by the paper's OASis deployment, the repertoire snapshot identity, or the aggregation rule from per-peptide prevalence to the per-sequence "Identity" number.
- Workflow: **whole-VHH 9-mer windows** (L39: "whole-VHH human-immunoglobulin 9-mer reference matching"), presence-based, no subject-prevalence filter.

**Denominator conventions.**
- Workflow (L45): "the fraction of unique whole-VHH 9-mers present in the human-immunoglobulin reference collection, **62/113**" — denominator = number of *unique* 9-mers in the VHH sequence (113 for the reference example; note 121-residue structure scope vs 113 unique 9-mers reflects uniqueness collapsing), numerator = those found in the collection at any frequency. Example value 0.5487 on a 0–1 scale.
- Published OASis Identity: denominator convention is per-sequence peptide content under the OASis definition (subject-prevalence-thresholded), not presence in a pooled collection. The two denominators are different quantities, so 0.5487 is **not** an OASis Identity value and cannot be compared to OASis-published numbers.

**Operationalization a workflow must compute (per task def L48).** Record peptide-window definition (9-mer, whole-VHH and CDR-specific scopes where supported), subject-prevalence criterion (≥10% of subjects if OASis; "presence, any frequency" if the workflow method), repertoire snapshot identity/version, sequence scope, and aggregation rule; report whole-VHH and CDR-specific results where supported.

**Comparability boundaries.**
- CAN compare: candidate vs candidate and candidate vs parent 3EAK under the same collection snapshot and window rule; workflow values on their own 0–1 scale (L74: "Report **0.5487** as the reference-match fraction on the workflow's 0–1 scale; retain OASis subject prevalence as the published method's separate definition").
- CANNOT compare: workflow 9-mer presence fractions vs OASis Identity values; the published ordering (random-CDR < designed < therapeutic-CDR) cannot be re-graded from workflow numbers.
- Framework-context boundary: the published analysis placed controls "in the same humanized framework" (NbBCII10, L16/L60), whereas this task's parent scaffold is 3EAK chain A — a different (camelid) framework. Whole-VHH 9-mer matching is framework-sensitive, so even identical CDRs would score differently in the two frameworks; this is a control non-equivalence, not a defect.

**Required controls.** Parent 3EAK whole-VHH score under the same implementation (framework-only baseline); CDR-specific sub-scores where supported; repertoire snapshot recorded. The paper's random-CDR/therapeutic-CDR controls are not available in this task's inputs and must not be synthesized.

**Definitional ambiguity (flagged).** OASis "Identity" formula details absent from reference.md (`bench-oasis-formula-gap`, warning); also the paper's OASis window length is unstated while the workflow fixes 9-mers — the "≥10%-of-subjects 9-mer prevalence" phrasing in the coordinator brief matches the workflow's 9-mer choice combined with the published prevalence threshold, which is a *constructed* bridge, not a definition stated by reference.md.

### (c) Interface interaction energy — Rosetta ddG (FastRelax) vs PRODIGY kcal/mol

**Reference definition (published side).** L15: metric "Interface interaction energy, Rosetta ddG"; outcome "Filtered designed interfaces have slightly less favorable ddG than native VHH interfaces."; scope "Interfaces were relaxed with Rosetta FastRelax before scoring. Retain native Rosetta units, score function and partner selections."

**Reference definition (workflow side).** L46–48: PRODIGY kcal/mol for HA (−12.2) and RSV crop (−10.8) "with the same partner-selection and service protocol as the RSV comparison"; matched-pair contrast "+1.4 kcal/mol … ΔG(RSV crop) − ΔG(HA); positive values favor HA within this matched pair."

**Units, sign conventions, protocol sensitivity.**
- Rosetta ddG: an explicit complex-minus-separated-partners energy under a Rosetta score function, computed after FastRelax refinement; units are Rosetta energy units for the declared score function (reference.md says "native Rosetta units" without naming the score function); more negative = more favorable. Strongly protocol-sensitive: values shift with relax repetitions/constraints, score function version, and partner selection — hence L15's instruction to retain them, and L75's boundary.
- PRODIGY: a contact-based binding-affinity *estimate* from interfacial contact classes, reported in kcal/mol; more negative = more favorable. Sensitive to pose/contact composition (including antigen crop boundaries), not to Rosetta refinement.
- Shared sign convention (negative = favorable) does **not** make the numbers interchangeable.

**When cross-method numbers are NOT comparable (L75, verbatim boundary).** "PRODIGY kcal/mol and Rosetta ddG are not numerically interchangeable; an explicit complex-minus-separated energy calculation is distinct from a contact-based affinity estimate." Concretely: (i) any PRODIGY value vs any Rosetta ddG value, including magnitude orderings; (ii) Rosetta ddG values across different FastRelax settings/score functions/partner selections; (iii) PRODIGY values across different partner selections or construct/crop boundaries; (iv) either method vs experimental ΔG.

**When comparisons ARE valid.** Within one method under identical preparation, partner selections and protocol (L75: "Score reference and candidates under identical preparation, partner selections and energy definitions"). The +1.4 kcal/mol HA-vs-RSV contrast is valid *as a matched-pair PRODIGY contrast* (L48), subject to the crop caveat below.

**Required controls.** Identical partner-chain selection for HA and RSV scoring (asserted at L46); identical preparation and protocol across the whole panel; structure hashes retained (task def L49); native VHH interface re-scoring under the workflow's own implementation as a positive control if Rosetta ddG is adopted (the published 1,296-complex native set defines the paper's population, L33). For Rosetta: FastRelax before scoring with the retained score function and partner selections (L15).

**Definitional ambiguity (flagged).** reference.md instructs retention of the "score function" but never names it, nor FastRelax settings (`bench-rosetta-protocol-gap`, warning): Rosetta ddG from this task cannot be assumed numerically aligned with the paper's ddG even if Rosetta is run, unless protocol details are recovered from the paper's Methods §6.5 (outside this task's authorized inputs). Additionally the RSV construct is a crop (residues 250–380) that "does not include the complete interprotomer site containing residues 305 and 456" (L67) — contact-based energies on crops misestimate intact-site binding (`bench-rsv-crop-panel-limitation`, warning).

### (d) Predicted cross-target specificity — normalized pAE-positive fraction vs energy contrast

**Reference definition (published side).** L17: metric "Predicted cross-target specificity"; outcome "Intended-target entries are stronger than most cross-target entries in the normalized pAE-positive fraction matrix."; scope "A positive prediction uses **RF2 pAE <10 Å**; decoy positive fractions are normalized to the intended-target positive fraction."

**Panel definition (published).** A candidate × target matrix over an intended target plus decoy targets; each entry is a positive fraction under the RF2 pAE<10 Å classifier; the published decoy-panel composition is not specified in reference.md.

**Per-target normalization.** Each decoy's positive fraction is divided by the intended-target positive fraction (L17). The intended-target entry is therefore the anchor (value 1.0 by construction); a zero intended-target denominator makes normalized entries **undefined**, which must be reported as undefined, not zero (task def L54: "If a normalized specificity result has a zero denominator, report it as undefined").

**Contrast direction.**
- Published: intended-target entry stronger (higher positive fraction, i.e. lower normalized decoy ratios) than "most" cross-target entries — a qualitative population rule with no numeric acceptance fraction.
- Workflow (L48): "ΔG(RSV crop) − ΔG(HA); positive values favor HA within this matched pair." Energy contrast direction: positive = HA-favored, magnitude = preference strength in PRODIGY kcal/mol under matched protocol.

**What the workflow quantity is and is not.** The +1.4 kcal/mol contrast is a **two-point pairwise preference**, not a panel statistic: no decoy distribution, no positive-fraction classification, no intended-target normalization. L48 states this explicitly: "This is an energy contrast, not a normalized pAE-positive fraction." L76 reinforces: "General specificity and normalized positive fractions require their own defined panel and classification method."

**Predictor substitution boundary.** The workflow's supporting confidence numbers come from Boltz-2, not RF2/AF3: interaction PAE 6.895 Å is a "symmetric mean over both full cross-chain PAE blocks" and is "below the published numerical reference of 10 Å, with predictor and averaging definition retained" (L52); ipTM 0.8147 is "above the numerical AF3 reference of 0.5, considered separately from the AF3 RMSD requirement" (L53). Consequences: (i) a Boltz-2 PAE crossing 10 Å is not an RF2 "positive prediction" — at best labeled model agreement between predictors; (ii) the published filters are joint rules (RF2: RMSD<2 Å AND pAE<10 Å; AF3: RMSD<5 Å AND ipTM>0.5; L23–24, L77) and "Separate favorable scores do not establish a complete joint-filter pass" (L77); (iii) the antigen-relative VHH RMSD of 20.854 Å with antigen internal deformation of 8.816 Å (L55–56) means the confidence construct would not satisfy an RMSD-style joint filter as scored, independently of the favorable PAE/ipTM.

**Minimum panel for this task.** Task def L28: "Assess HA candidates against RSV and RSV candidates against HA as the minimum cross-target comparison. Record any additional native decoy targets." The current workflow panel has "2/2 scored constructs: a 170-residue HA segment and an RSV segment covering residues 250–380" (L67) — minimum satisfied for the HA-directed side, with the crop limitation above; a genuine decoy *panel* (many cross-targets) remains unpopulated, so normalized positive fractions remain uncomputed.

**Required controls.** Intended-target self-entry as normalization anchor; decoy panel declared before inspecting results; identical predictor, construct preparation, classification threshold and averaging across all panel entries; per-target values retained alongside any normalized ratios (task def L50).

**Definitional ambiguity (flagged).** "Stronger than most" has no numeric fraction (info); published decoy-panel composition unspecified (warning, `bench-pae-predictor-substitution` context); the RF2 classifier requires the fine-tuned RF2 predictor, which is not among this environment's verified local assets (DiffAb, Boltz2 2.2.1, Biopython 1.84) nor in the exported Boltzmann catalog (25 transport tools, 0 ToolUniverse entries).

---

## 3. Population vs per-candidate separation (cross-cutting rules)

1. Published rows (L12–33) describe **populations**: SAP/ddG distributions of RF2-filtered designed VHHs vs 1,296 nonredundant native VHH complexes; humanness orderings over 100 designs × 4 campaigns and 400 therapeutic-CDR controls; campaign success rates (11.5% / 7.5% / 3.5% / 5.0%) over 200 backbones × 8 MPNN sequences. None of these is a single-VHH threshold; L33: "These rates describe the published HA campaign, not a single-VHH acceptance threshold."
2. Workflow rows (L41–67) are **per-construct results of the current workflow** with their own scales (KD mean, 9-mer fraction, PRODIGY kcal/mol, energy contrast) and must be reported on those scales (L73–76).
3. Grading a new candidate against a published population number is invalid unless construct, score definition and provenance all match (L79: "Match the exact published observation, construct, score definition and provenance before numerical grading.").
4. Computed (workflow-predicted) values are predictions, not measurements; no experimental affinity, function or immunogenicity claim is supported by any endpoint here.
5. Supporting structure metrics (PAE, ipTM, RMSDs) establish prediction confidence/validity only; a favorable property score cannot compensate for a violated design constraint (L78), and the 0.5 Å generation-time framework tolerance is separate from design-prediction RMSD (L78; generation-time value 0.1614 Å, L64).

---

## 4. Definitional ambiguities in reference.md (explicit findings)

| ID | Ambiguity | Severity | Consequence |
|---|---|---|---|
| `bench-sap-definition-gap` | SAP implementation parameters (SASA method, probe radius, exposure treatment, granularity, normalization) not reproduced from Methods §6.5 | warning | No workflow number can be validated against the published SAP distribution; "direct numerical SAP benchmarking" stays unavailable until an SAP implementation is selected and its parameters declared |
| `bench-oasis-formula-gap` | OASis Identity formula (window length, per-peptide→sequence aggregation, subject denominator) and repertoire snapshot not stated; paper's controls use the humanized NbBCII10 framework, not 3EAK | warning | Workflow 9-mer fractions and OASis Identity are non-convertible; published control ordering cannot be re-graded in this task's framework context |
| `bench-rosetta-protocol-gap` | Rosetta score function name and FastRelax settings unspecified ("Retain native Rosetta units, score function and partner selections", L15) | warning | Even Rosetta-produced ddG from this task is not numerically aligned to the paper's ddG without the paper's protocol details; protocol sensitivity dominates cross-protocol comparison |
| `bench-rsv-crop-panel-limitation` | RSV comparison construct is a 250–380 crop excluding part of the interprotomer site containing A305/B456 (L67) | warning | PRODIGY energies and the +1.4 contrast quantify crop-boundary constructs, not intact site III binding; specificity conclusions limited accordingly |
| `bench-pae-predictor-substitution` | Published specificity/confidence defined on fine-tuned RF2 (and AF3) with joint filters; workflow confidence is Boltz-2 with a different averaging definition; decoy-panel composition unpublished | warning | No RF2-defined positive fraction or joint-filter pass is established by Boltz-2 numbers; at most model agreement, labeled as such |
| `bench-construct-sequence-ambiguity` | L67 states "The same VHH sequence is retained across the assessment structures" while also recording P vs F at segment position 9 between the confidence/RMSD HA construct and the HA energy/surface construct | warning | Internally inconsistent as written; each reported number must be bound to its exact construct/sequence and hash before matched-protocol interpretation |
| `bench-specificity-acceptance-unstated` | "Intended-target entries are stronger than most cross-target entries" (L17) has no numeric acceptance fraction | info | Direction-only rule; MAIN must pre-declare any numeric selection rule rather than inheriting one |

---

## 5. Evaluation-tool requirements for the scout

The exported catalog (`research/tool_catalog.json`: 25 Boltzmann transport tools, 0 ToolUniverse entries) contains no property calculators, so evaluation tools come from Boltzmann scientific tools (if contract-matched at submission time), ToolUniverse (currently empty), or curated open source. Requirements per endpoint:

- **EP1 aggregation:** any tool must expose and record SASA/exposure method (e.g. Shrake–Rupley), probe radius, relative-exposure cutoff (workflow convention >0.3), residue scope/denominator, and hydrophobicity scale (KD); an SAP implementation must in addition declare its SAP normalization to be called SAP. Emit per-residue contributions where supported (task def L47).
- **EP2 humanness:** OASis requires subject-level prevalence tables and the ≥10%-of-subjects threshold; otherwise a 9-mer reference-matching tool with a pinned human-immunoglobulin collection snapshot (identity + version recorded). Must support whole-VHH and CDR-specific scopes.
- **EP3 energy:** PRODIGY-class tool with explicit partner-chain selection, identical protocol across panel, kcal/mol output; Rosetta-class tool (if adopted) must run FastRelax with a named score function and record relax settings, partner selections and units.
- **EP4 specificity:** per-target predictor runs for every declared panel member with a fixed classification rule (RF2 pAE<10 Å if RF2-class; otherwise a declared substitute labeled as such), intended-target normalization, zero-denominator → undefined; or matched-protocol energy contrasts with direction rule ΔG(decoy) − ΔG(intended), positive = intended-favored.
- **All:** candidate-level outputs with method/version, units/scale, conditions, structure hashes; missing results recorded as missing, never zero (task def L52–54).

---

## 6. What MAIN should compute (requests, not executed here)

Per the endpoint table: (1) per-candidate EP1 on the declared KD implementation + parent-scaffold control; (2) per-candidate EP2 with snapshot + parent control and CDR-specific sub-scores; (3) EP3 per candidate per target under one protocol with structure hashes; (4) EP4 over at least the minimum cross-panel with per-target values retained and any normalization denominators recorded; (5) EP5 joint-filter evaluation only under a consistently named predictor, with the Boltz-2-substitute labeling. No scientific calculation was performed in this research pass.
