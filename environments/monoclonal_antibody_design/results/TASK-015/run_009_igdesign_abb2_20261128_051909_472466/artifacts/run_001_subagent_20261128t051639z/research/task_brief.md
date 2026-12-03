# Task 015 end-to-end run — authoritative brief for research/review workers

## Identity and scope
- Task: task_015_il36r_igdesign_cdr_redesign — Spesolimab anti-IL-36R heavy-chain CDR redesign on a fixed framework + native paired VL, evaluated against the unmodified reference.
- User request: run the task end to end via antibody-specialist-v2, with parallel workflows where feasible; benchmark against the task's benchmark folder; read ENVIRONMENT_SPEC.md + relevant READMEs; save under this run folder; continue through execution, benchmarking and independent result review.
- Output root (ONLY authorized run folder): /home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z
- Ledger root (task-local): same folder/.execution/ledger.sqlite3 (already initialized; do NOT create a second ledger).

## Frozen inputs — hashes verified against input_pins.json (no drift)
- Task definition: science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_015_il36r_igdesign_cdr_redesign.md — sha256 0685a447f7aa37abec6739cf8302710f51ee1796c5ea2fa7a59221d0b67ed781
- Benchmark reference: .../benchmark/monoclonal_antibody_design/task_015_il36r_igdesign_cdr_redesign/reference.md — sha256 ac4f1a88d84f4a5c16e413fc9f14b8dd71e76b483ab351835d61daa3687ca743
- ENVIRONMENT_SPEC.md: sha256 13ab42a290732b930361ca5f7c6ab67a81b24a43bb62c10a9130d7d69a4c6e47
- Task definition/benchmark reference are frozen inputs; do not edit/replace/delete them.
- Staged structural input (copied): this run/src/inputs/6u6u.pdb — sha256 0394e403b0bea88fb6b38f96b489214a39446a99ca4e0b5060ed1643464b0d5b (chains H=VH+CH1 221 aa, L=kappa VL+CL 214 aa, R=IL-36R ECD 197 aa)
- Staged released table: this run/src/inputs/Spesolimab-IL36R.csv — sha256 5ee0782ad74cd0a5b955403ee5ee9fd374df6503be964f25a559a9c6670244ca

## Verified reference facts (ANARCI/SEQRES checked in saved task-015 runs)
- Native VH (119 aa): QVQLVQSGAEVKKPGASVKVSCKASGYSFTSSWIHWVKQAPGQGLEWMGEINPGNVRTNYNENFRNKVTMTVDTSISTAYMELSRLRSDDTAVYYCTVVFYGEPYFPYWGQGTLVTVSS
- Native VL (108 aa): QIVLTQSPGTLSLSPGERATMTCTASSSVSSSYFHWYQQKPGQAPRLWIYRTSRLASGVPDRFSGSGSGTDFTLTISRLEPEDAATYYCHQFHRSPLTFGAGTKLEIK
- Native CDRs: HCDR1 GYSFTSSW (8), HCDR2 INPGNVRT (8), HCDR3 TVVFYGEPYFPY (12). Editable 0-based variable-domain positions: HCDR1 25-32, HCDR2 50-57, HCDR3 96-107. On the full 221-aa H chain these are 1-based 26-33, 51-58, 97-108.
- Two separately labelled edit scopes: HCDR3-only and HCDR123. Framework, HCDR1/2 (in HCDR3 scope), the entire VL and antigen are protected.

## Benchmark reference (published, separate scope)
Predictor-specific scRMSD (Å) of the UNMODIFIED reference — not candidate scores: ABB2 H1/H2/H3/H123/Fv = 0.6209/0.3009/0.6636/0.5699/0.3777; ABB3 0.6263/0.3967/1.1363/0.8428/0.5498; ABB3-LM 1.1884/0.7102/1.2133/1.0856/0.6509; ESMFold 1.0185/0.6513/3.3469/2.2844/1.1768. Only directly comparable when predictor/reference geometry/atoms/alignment agree.
AAR definitions: 1-shot = one sample; best-of-100 = max over a separately specified 100-sample pool; per-CDR maxima may belong to different sequences.

## Proven verified toolchain on this host (from the 5 saved completed task-015 runs — reuse, do not re-derive)
- IgDesign env: /home/boltzmann10/anaconda3/envs/igdesign (torch 2.15+cu132, transformers 4.44.2, CUDA available). Source repo: /home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign (pinned 70431eef). Checkpoints: ckpts/igdesign_acvr2b_holdout.ckpt (11 GB, LMDesign) + igmpnn_acvr2b_holdout.ckpt. Memory-safe fp16 wrapper exists in saved run_001 code/run_igdesign.py (torch.load weights_only=False compat; fp16 ESM on GPU; PMpNN fp32; dtype-aware prevent_invalid_tokens).
- AntiBMPNN: platform job via Boltzmann connector (saved run_003/004 submitted requests + prepared complex_hlr_6u6u.pdb, masks H 97-108 / H 51-58+97-108, generation_count 40).
- Boltz2 Fv structural evaluation: platform Boltz2 job; saved run_005 code/build_panel.py + analyze_boltz2.py (backbone N/CA/C/O, Kabsch fit on VH+VL framework excluding CDRs, per-region scRMSD in Å vs experimental 6u6u Fv).
- Local helper: /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/scientific_validation/structural_metrics.py.

## Hardware / resource policy (measured this session 2026-11-28)
- RTX 3090 24 GB: 24116 MiB free, 0% util. RAM: ~15.4 GB available, swap 2.8 GB free. Exclusive GPU/RAM locks exist at /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_{gpu,ram}_stage.lock (no holders). Reserve 2 GiB; defer heavy GPU at >=90% compute or inadequate capacity; reconcile accepted jobs before retry; do not evict or clear swap.

## MAIN frozen design intent (prospective; freeze before generation)
- Workflow W1 IgDesign HCDR3-only masked reconstruction: 1-shot (1 sample) + best-of-100 (100 samples), seed 0, native HCDR3 kept in evaluator.
- Workflow W2 IgDesign HCDR123 masked reconstruction: same budgets/seed.
- Workflow W3 AntiBMPNN HCDR3-only redesign: 40 samples, fixed backbone, native VL.
- Workflow W4 AntiBMPNN HCDR123 redesign: 40 samples.
- Workflow W5 matched structural consistency: unmodified reference + distinct top-3 from each of W1-W4 (13 Fv models), identical preparation/predictor/atoms/alignment, Boltz2 panel.
- Selection: IgDesign by ascending CE loss (distinct sequences); AntiBMPNN by generation score (distinct). Report 1-shot and best-of-100 AAR separately. Keep published predictor scores separate from executed Boltz2 metrics.
- Required deliverables in this run/results/il36r_results/: designed_sequences.fasta, shortlist.csv, metrics.json, benchmark_comparison.csv, report.md.

## Research questions for the workers
- antigen-researcher-v2: verify Spesolimab/IL-36R/6U6U identity, construct, chains, CDR numbering and interface context; flag any provenance gap.
- antibody-tool-scout-v2: shortlist MAIN-accessible tools/endpoints (IgDesign local + AntiBMPNN/Boltz2 platform), with task-fit/endpoint evidence/readiness — discovery only, no execution.
- antibody-workflow-scientist-v2: propose distinct feasible workflow graphs for the frozen design intent, dependencies, controls, same-operation alternatives.
- monoclonal-benchmark-analyst: check endpoint/control comparability, AAR definitions, predictor-scope separation, matched evaluation protocol.
- monoclonal-evidence-reviewer-v2: readiness review of inputs, masks, frozen settings and benchmark interpretation.

MAIN identity: session 20261128_051909_472466 (profile default). Tool catalog export: this run/research/tool_catalog.json (main_session not persisted; catalog is metadata-only, not a health probe).
