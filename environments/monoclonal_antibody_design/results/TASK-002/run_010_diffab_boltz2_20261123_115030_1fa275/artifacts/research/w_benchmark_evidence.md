# Benchmark evidence and comparison protocol — task_002 (Germinal PD-L1 scFv)

Phase: research/readiness (benchmark analyst, run sa-2-d95e2714). No model runs, no
submissions. All numbers below traced to on-disk sources with hashes.

## Sources (verified this phase)

| Source | Path | sha256 |
| --- | --- | --- |
| Benchmark reference (published values + scopes) | /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_002_pdl1_epitope_targeted_scfv_design/reference.md | 43d0ae3e7bf1b20728a35f48f8e6ab893b53840253e31731e4b45d8b110549cf |
| Prior executed Boltz2 H5 reconstruction | /home/boltzmann10/shared_metric_tools/results/task002_h5_rmsd.json | 29361f5cd0e72bacf849e930fc1f00d1ae4e94569f0fd0d805c9bccd029cec9f |
| H5+PD-L1 sequences (evaluation-only) | /home/boltzmann10/shared_metric_tools/prepared/task002_h5_pdl1.fasta | 5bbf5f426764a2394899b657f257b6be0896b782563eb39d39260f066b1010e2 |
| Prior reviewed dossier | /home/boltzmann10/MONOCLONAL_SUBAGENT/task_002_pdl1_epitope_targeted_scfv_design/research/dossier_reviewed.md | 2bbb72d42ef926a6d979cc748229faac0b55ee69baa707896b0802fb414ceee9 |
| Metric library (rmsd/tm/lddt) | /home/boltzmann10/shared_metric_tools/metrics.py | dc2b541f8ee1465584b72919e013e13616c409817ece6219fef3481599ab22d9 |
| CDR-identity tooling | /home/boltzmann10/shared_metric_tools/id35tl.py | 35226d59ca6f395cc8a9c2f99c1f90aa2c1f0bc258b98d66826347ebd8bc7195 |

Primary study: Germinal, Nat Biotechnol (June 2026), doi:10.1038/s41587-026-03187-0;
PMC13366713. H5 deposition: PDB 35TL (3.93 Å cryo-EM), EMDB EMD-77181 (verified real).

## What each published number measures

1. **H5 Cα RMSD 1.25 Å** — global Cα RMSD between the study pipeline's own prediction
   of the single PD-L1/H5 complex and the experimental 35TL coordinates. Predictor =
   the paper's pipeline; scope = one individual complex (H5 reconstruction). Lower is
   better. It is NOT a property of H5 the molecule, not a threshold, and not ground
   truth for any other sequence.
2. **470** — count of PD-L1 scFv designs passing the study's computational filters.
   Campaign-yield aggregate under the study's filter definitions and sampling budget.
   Not affinity, not per-candidate quality, not a success rate.
3. **48** — designs selected for experimental validation. Selection count only; says
   nothing about computational accuracy and is not a computational success rate.
4. **CDR identity ~40%; <52%** — dataset aggregate of scFv CDR identity to known
   sequences across the paper's PD-L1/IL3 design context. Per reference.md it is
   explicitly "not an H5-specific score". Lower = more novel. It is a cohort summary,
   not a per-candidate threshold that can be assigned to a new molecule.
5. **IS ≤ 0.2** — interface similarity to known complexes under the study's IS
   definition and database; the one published value that functions as a filter
   boundary. Lower = greater interface novelty under that definition. Applicability
   to new candidates requires the same calculator and database version.

## What the executed 14.942 Å measures

Local Boltz2 prediction of H5+PD-L1 (3 chains: PD-L1 A + VH + VL, V-domain sequences
per prepared FASTA; 35TL chains B/C also contain CH1/CL, so matching is V-domain
position-matched). Kabsch alignment on PD-L1 chain A Cα, then position-matched Cα
RMSD over the H5 antibody chains: **14.942 Å** (VH 19.112, VL 8.231, whole-complex
12.716). Confidence: ipTM 0.9262, pTM 0.9437, pLDDT 0.9549. Predictor = local
Boltz2, not the study pipeline. High ipTM with large antigen-superposed antibody RMSD
indicates confident folding but different epitope pose/orientation under this
alignment protocol — an expected failure mode when comparing across predictors.

## Endpoint table (frozen before new-campaign execution)

| Endpoint | Meaning / units / direction | Construct & scope | Reference/control | Calculator & version | Match conditions | Comparability verdict |
| --- | --- | --- | --- | --- | --- | --- |
| H5 reconstruction Cα RMSD | structural agreement, Å, lower better | H5+PD-L1 complex, V-domain-matched chains | 35TL experimental coordinates (evaluation-only) | metrics.py Kabsch + position-matched CA RMSD; predictor = same as candidates | same predictor, same alignment scope, same chain/residue map, same construct | 1.25 (study pipeline) vs 14.942 (Boltz2): **non-comparable as reproduction** (different predictor); **conditionally comparable** only as different-predictor reconstructions of the same target, reported side by side |
| New-candidate structural evidence | ipTM, interface PAE, per-chain/CDR pLDDT; contacts, interface area, H-bonds, clashes | new scFv + PD-L1 (full target context; chain-B seed handling per Germinal yaml) | H5 arm as control; epitope set {I37,Y39,E41,R96,M98; W40} | chosen predictor + metrics.py; frozen per-candidate protocol | internal consistency: same predictor/protocol for all candidates and for H5 control arm | **valid within-campaign (relative)**; no published per-candidate ipTM exists to compare absolutely |
| Docking accuracy (DockQ) | model-vs-native interface accuracy | H5 reconstruction only | 35TL native + valid chain/residue map | official DockQ implementation | native exists only for H5 | **valid for H5 arm only if DockQ + maps obtained; unavailable for new sequences** (no native); predictor-vs-predictor agreement must be labeled model agreement |
| CDR identity | identity % to comparator CDRs, lower = more novel | six CDRs, Germinal lengths [8,8,13,6,6,9], frozen numbering | H5 (and/or named sequence database, scope recorded) | id35tl.py chain mapping + frozen identity definition | identical CDR definition, numbering, comparator set | per-candidate identity **vs H5 is a new measurement**; published ~40%/<52% is a **cohort aggregate to known sequences** — not assignable to a new molecule |
| Interface similarity IS | score vs known complexes, lower = more novel | scFv–PD-L1 interface | study's known-complex database | the study's IS calculator (identity unverified) | same calculator + same database version | **valid only with the study calculator/database; otherwise unavailable or labeled validated reimplementation** |
| Paired-domain integrity | framework edits, VH-linker-VL order, linker AGGGGSGGGGSGGGS, protected regions | declared boundaries before design | parent trastuzumab scFv framework (dossier §1) | sequence checks | declared constraints frozen pre-design | **valid new-campaign endpoint**; no published counterpart |
| Campaign counts | yields under frozen filters | whole new campaign | 470/48 study counts | MAIN-executed filters, definitions recorded | comparable only if filter definitions, input diversity, sampling budget all match | **non-comparable as thresholds**; report new counts separately as context |

## Valid comparisons for the new campaign

Valid:
- **H5 control arm, within-predictor:** every structural prediction (candidates and
  H5) run through the same predictor and identical RMSD/confidence protocol;
  candidate-vs-H5 differences are then matched relative comparisons.
- **Per-candidate CDR identity vs H5** (and vs a recorded database scope) as a new
  measurement with a frozen CDR/numbering definition.
- **Epitope engagement metrics** computed identically across candidates and the H5
  control against the declared epitope set.
- **Paired-domain integrity** against the declared framework constraints.

Not valid:
- Comparing new Boltz2 (or other predictor) candidate RMSDs against the published
  1.25 Å as if it were a threshold or ground truth for different sequences.
- Using 470/48 as acceptance thresholds or expected yields; new counts go in
  benchmark_comparison.csv as separate new measurements with their own filter
  definitions.
- Assigning the ~40%/<52% cohort aggregate to any individual new molecule; if the
  campaign adopts a "[~40%, <52%) CDR identity vs H5" novelty band, it must be
  labeled a task-defined rule inspired by the study aggregate, not a published
  per-candidate criterion (the task framing "floor/ceiling vs H5" is a
  reinterpretation of a dataset-level number).
- Reporting IS for new candidates unless the study's IS calculator and database are
  identified and used (or a reimplementation is explicitly labeled and validated).
- Presenting confidence, contacts or novelty as experimental affinity/function.

Positive-control status: under the executed protocol, the Boltz2 H5 reconstruction
(14.942 Å vs 1.25 Å published, cross-predictor) does not reproduce the study's
structural agreement level. This **blocks absolute "1.25 Å-level" claims** for this
campaign's predictor; it does not invalidate relative within-campaign comparisons and
does not constitute a failure of the candidates.

## Missing evidence and blockers (affected stage → owner)

1. Published alignment protocol for 1.25 Å (global whole-complex fit vs
   antigen-superposed antibody RMSD) unverified from primary methods/supplement —
   affects whether 12.716 or 14.942 is the closer matched executed analog → scout
   (paper methods + SI, PMC13366713).
2. Study IS calculator identity and database version unknown → scout (paper SI /
   Germinal repo); until then IS = unavailable for new candidates.
3. Exact residue map used for V-domain position matching vs 35TL B/C (which include
   CH1/CL) — documented as "same sequences" in the result JSON; the explicit
   residue-correspondence file should be confirmed in shared_metric_tools before the
   comparison CSV finalizes → MAIN/analyst at packaging.
4. CDR identity definition (all six CDRs? identity vs similarity? numbering scheme)
   must be frozen before execution → this protocol proposes: all six CDRs, strict
   identity, Germinal CDR boundaries [8,8,13,6,6,9]; confirmation from coordinator.
5. 470/48 cohort scope (PD-L1-only vs combined PD-L1/IL3 context) for exact
   provenance labeling in benchmark_comparison.csv → scout.

## Scout evaluation-tool requirements

- Reuse (do NOT regenerate): task002_h5_rmsd.json + raw Boltz2 outputs in
  shared_metric_tools/results/task002_boltz2_local/ as the H5 control arm.
- metrics.py (Kabsch RMSD/tm/lddt) and id35tl.py retained as the frozen calculators;
  record versions/hashes in benchmark_comparison.csv.
- Identify/obtain the study's IS tool + database, or mark IS unavailable.
- Optional: official DockQ (github.com/wallnerlab/DockQ) if an H5-arm docking-accuracy
  number is wanted; requires explicit chain/residue maps for 35TL.

## benchmark_comparison.csv scope rule (for pdl1_results/)

Each row must carry: metric, value, class (source-reported / executed), predictor+
version, construct/scope (individual vs cohort), alignment/match definition,
comparator, and comparability label (matched / conditionally comparable /
non-comparable / unavailable / not-applicable). Published aggregate rows (470, 48,
~40%/<52%, IS≤0.2) must never appear as thresholds on per-candidate rows.
