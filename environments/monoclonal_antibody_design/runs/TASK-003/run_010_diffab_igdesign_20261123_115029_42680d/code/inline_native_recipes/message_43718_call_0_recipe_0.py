import json, hashlib, shutil, os, csv, datetime, glob
from pathlib import Path
ROOT = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
ENV = Path('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design')
TID = 'task_003_pd1_framework_guided_cdr_design'; RID = 'run_004_diffab_igdesign_comparison'
S = ENV/'src'/TID/RID
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def cp(src, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst); return dst
now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

# ---------- logs (2 files exactly) ----------
LG = S/'logs'
log_lines = [
 f"# Agent Scientist log — {TID} / {RID}", "",
 "## Chronological observable activity", "",
 "- 2026-11-23: MAIN session 20261123_115029_42680d loaded monoclonal-main-execution; verified specialist catalog; read task, environment specs, benchmark reference, prior runs 001-003 and two historical campaign dirs.",
 "- 2026-11-23: Research phase dispatched (antibody-specialist-v2 -> coordinator sa-0-ca46e094 -> 5 workers sa-0-0cc03dff/sa-1-ae8be1e8/sa-0-78e185ce/sa-0-bec2324a/sa-0-9ad1576d); verdict READY_WITH_CONDITIONS; all leaf digests re-verified by MAIN.",
 "- 2026-11-23: COND-1..8 discharged (lock adoption; COND-2 dual-cap selection script; COND-3 C9 label-guard assembler; seeds recorded; W2 driver RUN-constant diff; Boltz2 flock wrap; C93 wording; H965 Supp Table 7 locator). Ledger initialized; plan c3066caa imported (11 stages).",
 "- 2026-11-23 16:35: D1 DiffAb seed 20261123 (attempt 1 path bug, zero output, retained); attempt 2: 32/32 designs, FR CA-RMSD 0.0 A.",
 "- 2026-11-23 16:53: D2 IgDesign fp16 seeds 2000-2031: 32 samples -> 30 unique.",
 "- 2026-11-23 16:56: C1 gates 55/62 pass (7 DiffAb N-glyc hard-fails); pool 48 (25 W2 / 21 W3 + comparators).",
 "- 2026-11-23 17:19-19:58: E1 Protenix screening seed 101 x5 (attempt 1 MSA-path bug; attempt 2 terminal-kill at 4/48, partials archived; detached resume) 48/48 records.",
 "- 2026-11-23 20:07: E2 iface metrics 48/48; E3 seqmetrics 46 candidates, 0 near-duplicates.",
 "- 2026-11-23 18:54:26Z: S1 selection FROZEN (strict-cap 8; cap-then-fill 10) BEFORE refinement/concordance inspection.",
 "- 2026-11-23 18:55-19:55: E4 refinement seeds 101/102/103 x5, 10/10 records; screen5 outputs archived.",
 "- 2026-11-24 04:34-05:24: E5 Boltz2 (2 records deferred by sibling lock contention, completed via supervisor) 10/10; concordance DISCORDANT (global 0.4286) preserved; reporting-count fix patch retained.",
 "- 2026-11-24 05:31: R1 bundle (C9 lint PASSED, 454 rows); report fixes (freeze-ts literal; 33/46 denominators) verified by grep.",
 "- 2026-11-24 05:45: S1 invalidate -> v2 replacement chain (runtime-sanctioned; old bytes archived) after E5's frozen collector annotated shortlist.csv with boltz2 columns; all stages revalidated complete.",
 "- 2026-11-24: Final named-hierarchy result review dispatch blocked by the native explicit-request gate (mid-turn OOB naming not recognized; no bypass). Packaging + review pending.",
]
(LG/'agent_scientist_log.md').write_text('\n'.join(log_lines)+'\n')
(LG/'execution_summary.md').write_text(f"""# Execution summary — {RID}

## Preparation
- Inputs frozen byte-identical: stage0_sequences.fasta aa5b18a9..., stage0_complex.pdb acf76ca9... (prior campaign stage-0, Protenix seed_101/sample_0 pose).
- Editable scope: CDR-H3 H99-107 (7-18) + CDR-L3 L89-98 (9-11); 8 FR segments byte-protected; pairing protected; comparators H965/D12 never candidates.

## Tools
- DiffAb codesign_multicdrs.pt (692113b6...), env diffab, seed 20261123, batch 8, 32 samples.
- IgDesign ESM-2 3B LMDesign fp16, ckpt igdesign_acvr2b_holdout.ckpt (7aa89778...), seeds 2000-2031, 32 samples.
- Protenix protenix_base_default_v1.0.0 (2b7d5a8b...): screening seed 101 x5; refinement 101/102/103 x5.
- Boltz2 boltz2_conf.ckpt (090e82ac...), seed 37, 1 sample, layout A=VH B=VL C=PD-1.
- ANARCI kabat+chothia; gemmi+numpy interface metrics; shared lock /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock.

## Outputs
- 62 unique paired candidates (32 DiffAb + 30 IgDesign); 55 gate-pass; 46 evaluated + 2 comparators.
- Strict-cap shortlist 8 (4+4), frozen 2026-11-23T18:54:26Z; cap-then-fill reading 10.
- 33/46 evaluated candidates above matched H965 ipTM 0.6501; 43/46 above D12 0.6154.
- Refinement 10/10 (15 poses each); Boltz2 concordance discordant (global 12/28 = 0.4286; ab-ag 14/28 = 0.5), preserved not averaged.
- Deliverables: pd1_results/ five files + shortlist variants; benchmark_comparison.csv 454 rows in 6 labelled classes.

## Decisions
- Single defensible graph G1 (two-arm matched comparison); G2 not executed (no declared reconstruction dataset); G3 infeasible (no labelled panel) — both framing-only.
- S1 invalidate->v2 after E5's frozen collector annotated shortlist.csv (membership/ranks/freeze-ts unchanged); runtime-sanctioned replacements with archived old bytes.
- Receipt back-fills annotated (direct terminal/setsid launches; frozen plan lacks gpu_mb for the runtime scheduler).
- Known formal ledger defect: required_outputs registered as directory literal pd1_results/; runtime gate accepts regular files only; all five deliverable files carry active validated evidence.

Generated {now}.
""")
# workflow.md
wf = f"""# Workflow — {RID}

**Objective.** Matched two-arm comparison of two mechanistically distinct CDR-H3/L3 generators (DiffAb structure+sequence diffusion codesign vs IgDesign ESM-2 3B LMDesign fp16, antigen-conditioned) on the identical humanized framework/pose, under one frozen evaluation stack, with H965 and D12 as matched comparators — reproducing the paper's framework-guided CDR design setup at candidate level while keeping the published panel/campaign/reconstruction aggregates as separately labelled context.

## Input preparation
- stage0_sequences.fasta (framework+target) and stage0_complex.pdb (conditioning pose) copied byte-identical from the prior verified campaign stage-0; sha256 re-verified at read.
- Editable declaration: CDR-H3 (H 99-107, length 7-18) + CDR-L3 (L 89-98, length 9-11); FR-H1..H4/FR-L1..L4 byte-protected; germline-length CDR1/2; VH/VL pairing protected.

## Stages
1. **G1.D1 DiffAb arm** — design_pdb.py codesign_multicdrs [H_CDR3,L_CDR3], seed 20261123, batch 8, 32 samples (frozen w3 recipe; flock under shared_gpu_stage.lock). Collect: framework byte-check vs the tool's own REF1 construct; VL terminal K107 restored for FASTA only.
2. **G1.D2 IgDesign arm** — run_004 driver copy (RUN constant only; diff archived), fp16 6-patch recipe, seeds 2000-2031, 32 samples; masks hcdr3 [98,107) / lcdr3 [88,98), T=0.5.
3. **G1.C1 gates** — ANARCI kabat+chothia (64 records, all H/K) + frozen ev_gateseq recipe: FR byte-identity (8 segments), CDR windows, pairing, liability scan (new-Cys / N-glyc hard fails); lane-balanced cap -> 46 candidates + 2 comparators.
4. **G1.E1 screening** — Protenix sequence-only rediffusion, seed 101 x5, chain order VH,VL,PD-1, stage-0 MSA reuse with query-row replacement; fair per-record lock admission.
5. **G1.E2/E3 metrics** — epitope-overlap vs 26-res 4ZQK PD-L1 footprint (CA<10A, construct i=UniProt-24), paratope/contacts/CDR pLDDT; comparator CDR edit distances and near-duplicate flags.
6. **G1.S1 selection (frozen)** — deterministic pre-registered rank (ipTM -> overlap -> liabilities -> comparator distance); shortlist 10 max, cap 4/lane; BOTH cap readings emitted; freeze timestamp written BEFORE refinement/concordance outcome inspection.
7. **G1.E4 refinement** — seeds 101/102/103 x5 for shortlist + comparators; screening outputs archived.
8. **G1.E5 concordance** — Boltz2 seed 37, 1 sample, matched argv incl. comparators; per-record flock; sign-agreement only, never averaged.
9. **G1.R1 bundle** — C9 label-guard assembly (five record classes + historical_context; lint blocks release), metrics/report builders.

## Selection criteria
Strict-cap reading (canonical): 8 members, 4 per arm. Cap-then-fill reading retained as alternate. Comparators scored at every tier but never shortlisted.

## Constraints honored
- No published aggregate attributed to any candidate or to H965; H965 KD cited only as Supplementary Table 7 source_reported evidence.
- No computed AUROC/EF/AAR for run_004 (labelled panel and reconstruction dataset unavailable locally; one candidate cannot yield an AUROC).
- Historical campaigns referenced only as historical_context rows with campaign id + path + sha256; never pooled.
- UniProt-canonical C93 wording throughout; 4ZQK SER93 construct artifact not transferred.
"""
(S/'workflow.md').write_text(wf)
# run.yaml
ry = f"""run_id: {RID}
task_id: {TID}
workflow_id: G1_diffab_vs_igdesign_matched
status: completed_pending_review
lineage:
  parent: run_003_prodigy_ipsae_evaluation
  relation: 'fresh two-arm matched comparison on the frozen stage-0 framework/pose from
    fresh_mab_campaign_20261120T071458Z task_003 (byte-verified reuse); prior repo runs
    001-003 untouched'
config_json: ../../../configs/{TID}/{RID}.json
config_sha256: {sha(ENV/'configs'/TID/f'{RID}.json')}
counts:
  candidates_generated_raw: 64
  candidates_unique: 62
  gate_pass: 55
  gate_fail: 7
  evaluated_pool_records: 48
  shortlist_strict_cap: 8
  shortlist_cap_then_fill: 10
config:
  path: ../../../results/{TID}/{RID}/run.json
  sha256: PENDING_RESULTS_RUN_JSON
packaging_updated_utc: '{now}'
artifact_manifest: inputs/saved_artifacts.csv
"""
(S/'run.yaml').write_text(ry)
print('src package complete:', [p.name for p in S.iterdir()])