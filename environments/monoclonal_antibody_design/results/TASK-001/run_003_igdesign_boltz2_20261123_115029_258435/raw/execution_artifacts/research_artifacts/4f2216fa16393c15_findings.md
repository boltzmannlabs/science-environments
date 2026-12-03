# Evidence Review — task_001 (HER2/trastuzumab)

**Reviewer:** antibody-evidence-reviewer (run sa-0-5bdd871e) for coordinator monoclonal-antibody-design (parent sa-0-46756490). Date: 2026-11-19.
**Scope:** claims C1–C4 only; cheap verification (file reads + 3 terminal spot-checks). No inference, no jobs.

## C1. 1N8Z chains, VH/VL extraction, disulfides, CDR masks — CONFIRMED

- Chains A/B = Fab light/heavy, C = HER2: consistent with dossier §2 (REMARK-based; A 214 aa, B 220 aa, C SEQRES 607 = P04626 23–629, verified byte-identical in `derived/1n8z_analysis.json`). VH 120 aa / VL 107 aa asserted with sequences in dossier §3.
- **Mask–disulfide disjointness (arithmetic check):** VH Cys B22, B96 vs masks H 26–33 / 51–58 / 97–109 → no overlap. VL Cys A23, A88 vs masks L 27–32 / 50–52 / 89–97 → no overlap. ✓
- **CDR consistency vs `derived/cdr_summary.json` (ANARCII IMGT map):**
  - H CDR1 deposited {26,27,28,29,30,31,32,33} → range 26–33 ✓; CDR2 {51–58} ✓; CDR3 {97–109} contiguous, 13 tokens = 13 aa (SRWGGDGFYAMDY) ✓.
  - L CDR1 {27,28,29,30,31,32} → 27–32 ✓; CDR2 {50,51,52} ✓; CDR3 {89–97} contiguous, 9 tokens = 9 aa (QQHYTTPPT) ✓.
  - `null` entries are IMGT gap positions (dashed in `imgt_seq`), not deposited residues — the mask correctly uses deposited numbering. IMGT anchors verified: VH C23→22, C104→96, W118→110; VL C23→23, C104→88, F98(W118 slot)→98.
- Minor doc nit: dossier §5 table calls VL CDR1 "27–32 with 20A/20B insertions at N-term"; the JSON shows IMGT-internal gaps (31–36 unoccupied), not N-terminal insertions. Cosmetic; mask unaffected.
- Mask ranges are pairwise non-overlapping within each chain. ✓
- Note (per skill rule): an IMGT-window interval need not contain end−start+1 deposited residues — verified by actual tokens here, not assumed.

## C2. Epitope set + Ab-SELDON crop non-comparability — CONFIRMED

- <5 Å epitope (19 residues, deposited C numbering: P557…P605) all lie in subdomain IV (E501–N629 UniProt = deposited C 479–607 region); none coincide with the 7 annotated glycosites; no overlap with unresolved gaps (nearest gap C581–590 ends one residue before first contact C591 — dossier states this correctly).
- Crop arithmetic: deposited C486–607 → 607−486+1 = **122 residues** ✓ matches the claimed Ab-SELDON reduced-complex HER2 chain; all 19 epitope contacts fall inside the crop. Published REF15 REU therefore describe the reduced context; full-ECD new-run scores (and any non-REF15 scorer, see C3) are **non-comparable** — dossier's conclusion is sound and the plan operationalizes it (§3.5). Note the crop files (sha 26e43537…/f4c49361…) were not found on disk this session per plan §0.1 — regeneration with reversible map is required if D0-b is chosen (plan already says this).

## C3. Environment corrections — CONFIRMED (spot-checked 2026-11-19)

- `/home/boltzmann10/Dileep_kumar/PXDesign/` → **absent**. PXDesign service code (Dockerfile, download_tool_weights.sh, main.py, examples) at `/home/boltzmann10/agent_sci_boltpro_errors_tools/pxdesign`; no downloaded weights → `setup_required` correct.
- AntiBMPNN assets: `/home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn/antibmpnn_model_weights/` contains **11 checkpoints** `antibmpnn_000–100.pt` (step 10). Minor wording nit: assessment §3 says weights "antibmpnn_000–100.pt (11 ckpts, ~20 MB each, dated Aug 19)" are in the service dir — they are one level deeper, in the `antibmpnn_model_weights/` subdir. Substance confirmed.
- `conda env list`: **`abmpnn_gpu` exists**; **no `pxdesign` env**. ✓
- PyRosetta: `import pyrosetta` fails in base env → **absent**, consistent with assessment; REF15/REU not locally computable. ✓

## C4. Workflow plan safety gates — CONFIRMED with minor flags

| Required gate | Plan location | Verdict |
|---|---|---|
| (a) Unmodified reference, identical conditions, every lane | §1 S2 (mandatory reference control, same batch/session); §3.1–3.2 (same construct/prep; within-scorer deltas only); W2.2 (WT + mutants, identical pdb_path) | enforced ✓ |
| (b) CDR-mask + disulfide + pairing before scoring | §4 gate 1 (120/107 lengths; mask-only edits; framework byte-identical; disulfide Cys; zero new Cys; antigen untouched); §0.2 per-application asserts; W1.3 QC node | enforced ✓ |
| (c) Duplicate filtering | §4.5 (exact pair dedup + ≥95% clustering); W1.4 (dedup vs reference and published endpoints, collisions flagged as controls) | enforced ✓ |
| (d) Published-value firewall | §3.5 (published REU never in new-run fields; published sequences never returned as designs; every benchmark row labeled non-comparable) | enforced ✓ |
| (e) GPU memory check + batch cap | §1 memory safeguards (nvidia-smi ≥4 GB AntiBMPNN / ≥8 GB Protenix gates; batch ≤32; halve on OOM; empty_cache; serialized lanes; CPU 8-worker cap) | enforced ✓ |

Minor flags (none gate-weakening):
1. **Structural-quality thresholds frozen only after pilot** (§4.3: "frozen at S0 after the pilot's first real distributions are seen"). Post-hoc threshold setting is a mild bias risk; acceptable because freeze precedes the full-budget run, but the pilot must not leak into rankings.
2. **W2.1 namespace risk:** mutation positions derived from deposited B/A numbering but submitted in the DDG service's 1-based per-chain namespace — plan notes the convention but should add an explicit position-mapping assert before submission (same class of bug as the 121-aa pitfall it already guards).
3. Typos: §4.2 "paratore" (paratope); cosmetic only.
4. **Open coordinator decisions (by design, must precede execution):** D0 antigen-context declaration and mask-file freeze (§7); W2 additionally needs the live plugin contract check and a parent-frozen execution contract. These are declared blockers, not defects.

## Bottom line

- **Safe-to-execute-on:** C1 chain/sequence/disulfide/mask facts; C2 epitope set, crop arithmetic, non-comparability ruling; C3 corrected environment map (AntiBMPNN local route viable; PXDesign excluded; no PyRosetta); C4 all five safety gates present and enforceable.
- **Must-fix before execution:** (i) coordinator declares D0 once and freezes the mask file (S0); (ii) if D0-b, regenerate the C486–607 crop with reversible map (prior crop files absent); (iii) W2: add explicit deposited→service position-mapping assert before any DDG submission; (iv) W2/W3 remain blocked on live contract checks + parent-frozen execution contract, as the plan itself states.

**Artifacts audited:** dossier md (sha 1f71804f… per assignment evidence), `derived/cdr_summary.json`, `tooling/tool-assessment.md` (sha 04613c10…), `workflows/plan.md` (sha 7a7733e1…). Terminal spot-checks: PXDesign path absence, antibmpnn weights count (11 `.pt`), conda env list, PyRosetta import failure.
