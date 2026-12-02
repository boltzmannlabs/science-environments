#!/usr/bin/env python3
"""Write workflow_scientist_record.json + receipt (research-only artifact generation)."""
import hashlib
import json
import os

BASE = "/home/boltzmann10/.sci/cache/scratch/coord2_task001_research"
REC = os.path.join(BASE, "workflow_scientist_record.json")
RCPT = os.path.join(BASE, "workflow_scientist_receipt.json")
assert not os.path.exists(REC) and not os.path.exists(RCPT), "refuse to overwrite existing files"

AG = os.path.join(BASE, "antigen_researcher_record.json")
AGR = os.path.join(BASE, "antigen_researcher_receipt.json")
SC = os.path.join(BASE, "tool_scout_record.json")
SCR = os.path.join(BASE, "tool_scout_receipt.json")
BA = os.path.join(BASE, "benchmark_analyst_record.json")
BAR = os.path.join(BASE, "benchmark_analyst_receipt.json")
REF = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_001_her2_trastuzumab_interaction_optimization/reference.md"
CMP = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_001_her2_trastuzumab_interaction_optimization/comparison.md"
TASK = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_001_her2_trastuzumab_interaction_optimization.md"
DOSS = "/home/boltzmann10/MONOCLONAL_SUBAGENT/task_001_her2_trastuzumab_interaction_optimization/dossier"
RUN1 = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"

# ---- recompute every digest we cite (never trust prose) ----
ba_rec_sha = hashlib.sha256(open(BA, "rb").read()).hexdigest()
ba_receipt = json.load(open(BAR))
ba_native_registered = "98e104fe2dcf792e682303d742a16943d92f212d0bc5787d53f7e0aa74e61356"  # from assignment evidence
ba_agrees_receipt = (ba_rec_sha == ba_receipt["record_sha256"])

def art(p):
    return {"path": p, "sha256": hashlib.sha256(open(p, "rb").read()).hexdigest()}

def src(*paths):
    return list(paths)

AGREC, SCC, BAREC = AG, SC, BA
MAIN = "MAIN"
ME = "antibody-workflow-scientist-v2"
IDX = f"{RUN1}/src/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched"
RES1 = f"{RUN1}/results/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched"

# ---- preserved BA findings, verbatim (schema-compliant: the BA record is schema 2.0 and closed) ----
ba_findings_verbatim = json.load(open(BA))["findings"]

findings = []

def F(fid, claim, basis, sources, unc, stages, owner, sev, nxt):
    findings.append({
        "finding_id": fid, "claim": claim, "basis": basis, "sources": sources,
        "uncertainty": unc, "affected_stages": stages, "owner": owner,
        "severity": sev, "next_action": nxt,
    })

F("WF-001",
  "PORTFOLIO OVERVIEW. Three scientifically distinct workflow graphs are proposed for MAIN's next run, each distinct from run_001's AntiBMPNN fixed-backbone Kabat-mask CDR redesign and from each other: WF-A 'igdesign_codesign' (ESM-2 3B + igMPNN language-model inverse folding on the fixed 1N8Z complex, antibody+antigen conditioned, explicit IMGT mask; SC-001/SC-002); WF-B 'agcdr_backbone_resample' (Antibody RFD3 / agcdr_diff diffusion of CDR BACKBONES on the fixed framework+antigen, followed by a separate sequence-design step; SC-003); WF-C 'ppiflow_hotspot' (PPI Flow Antibody flow-based de-novo PAIRED CDR generation on the trastuzumab framework conditioned on dossier-derived HER2 hotspots; SC-004). The three differ in design object (sequence on fixed backbone vs backbone conformation vs hotspot-conditioned de-novo CDRs), not in seed, count or naming. Shared qualified preparation SP-0..SP-4 (WF-006) and a shared matched evaluation ladder EV-0..EV-6 (WF-008) are defined once and reused by all branches. SC-005 rfdiffusion_proteinmpnn is held as a fourth conditional route (WF-009).",
  "interpretation",
  src(AGREC, SCC),
  "Distinctness is a scientific judgment on generator family and conditioning object; none of the three generators has been exercised on this task's inputs (research-only, SC-001/SC-003/SC-004 uncertainties).",
  ["generation", "evaluation_design", "run_id_allocation"], MAIN, "info",
  "MAIN imports the WF-A/B/C stage IDs (SP-*, A-GEN, B-GEN, B-SEQ, C-GEN, EV-*, SHORTLIST, BUNDLE) into its task ledger as a dependency graph and freezes D0-D7 (WF-010) before any job submission.")

F("WF-002",
  "WORKFLOW A (igdesign_codesign). HYPOTHESIS: an LM inverse-folding decoder (ESM-2 3B + igMPNN) conditioned on BOTH the light chain and the antigen, on the fixed 1N8Z complex, samples CDR sequences more compatible with the crystal paratope-epitope geometry than run_001's per-chain antibody-MPNN sampling; because the backbone is fixed, the reference binding pose is retained by construction and any predicted gain is attributable to interface complementarity at fixed geometry. GRAPH: SP-0 freeze inputs (hash manifest, AG-001) -> SP-1 prepare relabelled complex copy (heavy=B, light=A, antigen=C per SC-001; task file is H/L/A so a relabel is REQUIRED) -> SP-2 declare mask (a) or (a)+{H50,H59,L49,L53} in namespace '1n8z_deposited_sequential' (AG-007/AG-010) and VERIFY that the service's fixed 0-based CDR position sets equal the declared CDRs -> A-GEN igdesign, N samples, condition_on_light_chain=true, condition_on_antigen=true, predict_light_chain=false -> SP-3 verify every candidate (lengths exactly 120/107, framework byte-identical to AG-003 sequences, no new Cys, H22/H96/L23/L88 unchanged, antigen untouched, all edits inside the declared mask; re-express mask in the platform's actual output namespace to dodge the 121-aa pitfall) -> SP-4 dedupe -> EV-0..EV-6 -> SHORTLIST -> BUNDLE. CONTROLS: unmodified trastuzumab reference carried through SP-3 and the entire EV ladder in the SAME batch (BA-001c); candidates restricted to the declared mask; dedupe-unique only. ENDPOINTS: Prodigy dG per VH-HER2 and VL-HER2 record (kcal/mol, lower better), Boltz2 ipTM/complex ipLDDT/CDR-local pLDDT per record (0-1), epitope recall metrics A-D (AG-009), heavy-atom clash count <2.2 A (BA-004 item 6). STOPPING/FALLBACK: fixed CDR sets mismatch -> local igdesign twin (SC-002) under shared_gpu_stage.lock with the verified 6-patch fp16 recipe; neither route yields >=8 verified unique candidates -> stop WF-A, record a valid negative result, do not top up with a different generator. RESOURCES: platform route = 1 remote job, zero local GPU; local route ~17.5 GB GPU peak, ~1-2 min per 100 samples on the RTX 3090, ckpt CPU-unpickle spike 11.5 GB > ~9 GB free RAM so the fp16/cuda map_location recipe is mandatory. EXPECTED ARTIFACTS: antibody_design_bundle/{designed_sequences.fasta, metrics.json, shortlist.csv, benchmark_comparison.csv, report.md} in her2_results/.",
  "interpretation",
  src(SCC, AGREC, f"{DOSS}/sources/local_run_notes.md", f"{DOSS}/derived/cdr_summary.json"),
  "Whether the platform igdesign fixed position sets equal mask (a) is unverified until MAIN qualifies inputs (SC-001); local route runnability on this task's inputs not exercised; 0-based IMGT position mapping is the top silent-failure risk (SC-002); LM inverse folding is not validated for affinity improvement - all endpoints are predictions.",
  ["input_preparation", "mask_declaration", "generation", "candidate_generation", "evaluation", "benchmark_comparison"], MAIN, "info",
  "MAIN: qualify SP-1/SP-2 first; submit igdesign ONCE and retain/poll the same job ID; if fixed sets mismatch, switch to the local fp16 route under the GPU lock; never automatically submit a top-up job.")

F("WF-003",
  "WORKFLOW B (agcdr_backbone_resample; generator Boltzmann job 'agcdr_diff', display 'Antibody RFD3'). HYPOTHESIS: the crystal CDR backbone conformations are not optimal for HER2 domain-IV contacts, so resampling CDR backbones conditioned on the fixed framework+antigen, then designing sequences on the resampled backbones, can reach interface geometries inaccessible to fixed-backbone sequence design (WF-A) - testing whether conformational flexibility, not just sequence, is the limiting factor. GRAPH: SP-0 -> SP-1' split 1N8Z into antibody_pdb_path + antigen_pdb_path in ONE coordinate frame (tool does not dock; verify per-chain atom counts 214/220/581 modelled) -> B-GEN agcdr_diff (num_samples S in 1-100, num_steps 50 default) -> B-VERIFY per-output framework RMSD per chain after superposition (documented void-output risk: CDR RMSD small while whole antibody translated; SC-003) -> B-SEQ sequence design on regenerated backbones (igdesign or AntiBMPNN with mask re-mapped onto the new CDR residues; framework positions fixed) -> SP-3/SP-4 -> EV-0..EV-6 -> SHORTLIST -> BUNDLE. CONTROLS: unmodified reference through the identical B-GEN+B-SEQ+EV path (its CDR backbones may also move - this quantifies the pipeline's own drift) AND through the plain EV path; the difference isolates backbone-resampling effect. ENDPOINT CONDITION (SC-003): CDR backbones move, so the fixed-1N8Z-CDR reading of the task is NOT met by this branch; framework and antigen ARE preserved. Any score from WF-B changes scoring conditions vs run_001 and vs WF-A and MUST be labelled non-comparable per benchmark criterion (3) (BA-003 enum). STOPPING/FALLBACK: void outputs (framework RMSD > declared cutoff after superposition, or missing chains) -> discard output, do not resubmit blindly; if <8 valid backbones survive B-VERIFY after one submission, stop WF-B and report as a negative result. RESOURCES: remote job (no local GPU); B-SEQ may need the local igdesign lock if the platform route is unavailable. EXPECTED ARTIFACTS: as WF-A plus per-candidate backbone RMSD table.",
  "interpretation",
  src(SCC, f"{DOSS}/antigen_dossier.task001-her2-trast-dossier-20261119.md", CMP),
  "Remote service availability and output shape unverified (SC-003); void-output behaviour documented historically; the task's fixed-complex-context wording may be read as forbidding CDR backbone changes - a MAIN/user decision (D5), not settled here.",
  ["input_preparation", "generation", "candidate_generation", "evaluation", "benchmark_comparison"], MAIN, "info",
  "MAIN: run WF-B only after WF-A's evaluation lane is validated; pre-declare that WF-B scores are non-comparable to WF-A/run_001 and label them so; verify framework RMSD per chain before any sequence design.")

F("WF-004",
  "WORKFLOW C (ppiflow_hotspot; generator Boltzmann job 'ppiflowantibody', PPI Flow Antibody). HYPOTHESIS: explicitly conditioning CDR generation on HER2 hotspot residues drawn from the crystal epitope (rather than on the whole antigen surface) drives the generated CDRs toward the reference binding region and yields the highest epitope-specific retention among the three branches - a different conditioning hypothesis from WF-A (whole-antigen inverse folding) and WF-B (backbone diffusion on existing CDRs). GRAPH: SP-0 -> C-PREP build IMGT-numbered FRAMEWORK-ONLY PDB from 1N8Z with CDR residues removed, leaving numbering gaps (wrapper detects integer jumps only, no insertion codes; H1,H2,H3,L1,L2,L3 order) - nontrivial prep from the deposited sequential numbering (AG-003/AG-010), must be validated by re-numbering with ANARCI -> C-GEN ppiflowantibody with specified_hotspots chosen from the canonical 19-residue <5 A epitope (AG-004), comma format WITHOUT colon; antigen_chain/heavy_chain/light_chain set; samples_per_target N; optional cdr_length ranges fixed to the trastuzumab CDR lengths -> C-SEQ sequence design on the returned CDR backbones -> SP-3/SP-4 -> EV-0..EV-6 (pose-retention is NOT guaranteed by generation and must be verified in the ladder; SC-004) -> SHORTLIST -> BUNDLE. CONTROLS: reference through EV path; an additional hotspot-free control sample set (hotspots omitted) if budget allows, to isolate the hotspot effect. ENDPOINT CONDITION: CDR backbones are generated de-novo; framework preserved natively (framework-only PDB). Scores are non-comparable to WF-A and run_001 (different scoring conditions) and must be labelled. STOPPING/FALLBACK: C-PREP numbering validation fails -> stop WF-C (do not feed a mis-numbered framework); <8 valid candidates after one submission -> negative result. RESOURCES: remote job; local CPU only for C-PREP. EXPECTED ARTIFACTS: as WF-A plus hotspot list and framework-PDB provenance.",
  "interpretation",
  src(SCC, AGREC, f"{DOSS}/derived/1n8z_analysis.json"),
  "Service availability unverified; hotspot choice from epitope evidence is a design decision; C-PREP IMGT-gapped framework construction from a sequentially numbered deposit is the main silent-failure risk (SC-004).",
  ["input_preparation", "mask_declaration", "generation", "candidate_generation", "evaluation", "benchmark_comparison"], MAIN, "info",
  "MAIN: attempt WF-C only if WF-A/B leave the retention objective unresolved or MAIN wants a hotspot-conditioning discriminator; validate C-PREP with ANARCI re-numbering before any submission.")

F("WF-005",
  "SAME-OPERATION ALTERNATIVES and exclusions across branches. For A-GEN: platform igdesign (SC-001) <-> local igdesign twin (SC-002), same model family = same scientific operation, switch venue only on fixed-set mismatch. For B-SEQ/C-SEQ: igdesign (antigen-conditioned) or AntiBMPNN on regenerated backbones (SC-009) - AntiBMPNN here is a SEQUENCE step on new backbones, not a repeat of run_001's hypothesis. Fourth conditional route: 'rfdiffusion_proteinmpnn' (RF-Antibody, SC-005), equivalent in spirit to WF-B with ProteinMPNN sequence design, held as a replacement if agcdr_diff fails. EXCLUDED generators: CDR_Generator (SC-006: heavy-only, no antigen/structure conditioning, no VL); epitope_abgen (SC-007: permanently poisoned, doc 6aff4f14ed8fe7fa991f8ad9 UNKNOWN never resubmit). Weak-distinctness only: re-conditioned AntiBMPNN (SC-009) is a condition change, not a distinct workflow - use only as control. Thermal_MPNN is not a generator (SC-008).",
  "interpretation",
  src(SCC),
  "Replacement qualification (igdesign vs AntiBMPNN for B-SEQ/C-SEQ) changes the sequence-design scorer conditions; whichever is chosen must be used identically for reference and candidates within that branch.",
  ["generation", "candidate_generation"], MAIN, "info",
  "MAIN: record venue/tool/settings identity for every A-GEN/B-SEQ/C-GEN stage; when a selected tool fails, preserve the objective and propose the compatible replacement listed here, labelling it as a protocol amendment linked to the old attempt.")

F("WF-006",
  "SHARED QUALIFIED PREPARATION (SP-0..SP-4), defined once and reused by all branches with input/tool/settings identity. SP-0 freeze inputs: task .md 7705b662..., reference.md (digest per WF-011 reconciliation), comparison.md 26fa31b1..., 1N8Z deposit ed934d36... (single pinned coordinate source; run_001/inputs/1n8z.pdb is byte-identical), reference VH 120 aa / VL 107 aa strings (AG-003), cdr_summary.json 0d519865... as the only numbering cross-map, 1n8z_analysis.json cc8a99b2... as the epitope source; deposited-to-prepared residue map for HER2 C (581 modelled of 607; gaps 102-110, 303-305, 361-364, 581-590; none intersect the epitope) and both Fv chains (AG-002). SP-1 complex preparation per generator contract (WF-A: B/A/C relabel; WF-B: split antibody/antigen in one frame; WF-C: IMGT-gapped framework PDB). SP-2 mask declaration ONCE in '1n8z_deposited_sequential': mask (a) H 26-33, 51-58, 97-109; L 27-32, 50-52, 89-97 (47 positions; no disulfide Cys; 18/22 paratope positions editable), optionally extended by {H50,H59,L49,L53} for 22/22 coverage (AG-007); never run_001's mask (b), which exposes the H96 disulfide cysteine and edits 21 IMGT-framework positions. SP-3 verification with hard asserts (lengths 120/107; framework byte-identical; no new Cys; H22/H96/L23/L88 unchanged; antigen untouched; edits inside mask; 121-aa heavy-output pitfall). SP-4 dedupe (unique VH/VL pairs). Every position-bearing artifact carries the namespace string (AG-010).",
  "interpretation",
  src(AGREC, f"{DOSS}/derived/cdr_summary.json", f"{DOSS}/derived/1n8z_analysis.json", f"{IDX}/code/stage2_verify_mask.py"),
  "Mask (a) is narrower than the Kabat CDR2 convention of the published literature (AG-007 uncertainty); the 4-position extension is a MAIN decision; any service gap-filling of C581-590 must apply identically to reference and candidates and be logged (AG-011 item 5).",
  ["input_preparation", "mask_declaration", "candidate_generation", "evaluation"], MAIN, "info",
  "MAIN: write SP-0 manifest hashes, the namespace string and the frozen mask lists into the run config and every position-bearing artifact header before any job.")

F("WF-007",
  "RUN-ID/NAMESPACE PLAN. The directory run_002_igdesign_codesign exists under src/ and results/ with EMPTY scaffold dirs only (created 2026-11-23 11:47; no files, no config; SC-019, BA-008) - an incomplete name claim, not evidence of work. Proposed allocation: if MAIN executes WF-A first, populate run_002_igdesign_codesign ONLY after confirming it is still empty and the name matches the executed workflow (an igdesign fixed-backbone run fits the name); otherwise choose a new descriptive ID and leave the empty scaffolds untouched with a note. WF-B -> run_003_agcdr_backbone_resample; WF-C -> run_004_ppiflow_hotspot (IDs are proposals; MAIN decides after inspecting configs/, src/ and results/ immediately before execution). Candidate namespace per branch: T001-A-### (WF-A), T001-B-### (WF-B), T001-C-### (WF-C) so no collision with run_001's T001-C### scheme can occur; every candidate record carries run_id, generator, venue, mask hash and parent job ID. Published Ab-SELDON sequences are comparison controls only and are never emitted into designed_sequences.fasta.",
  "interpretation",
  src(SCC, BAREC, f"{RUN1}/results/task_001_her2_trastuzumab_interaction_optimization/run_002_igdesign_codesign"),
  "Intent of the empty scaffolding is unknown (possibly a reserved slot from a concurrent session; BA-008 uncertainty). Run-ID numbers are proposals, not claims.",
  ["run_id_allocation", "candidate_generation", "benchmark_comparison"], MAIN, "info",
  "MAIN: inspect the three per-run directories immediately before execution, adopt or rename per the rule above, and never overwrite run_001 evidence or the empty scaffolds without a recorded reason.")

F("WF-008",
  "SHARED MATCHED EVALUATION LADDER (EV-0..EV-6), applied identically to reference and candidates within one batch (BA-001 a-g). EV-0 LANE GATE: submit the UNMODIFIED REFERENCE FIRST; require non-zero crystal-epitope recall (AG-009 metric A, <5.0 A heavy-atom, 19-residue set from 1n8z_analysis.json) in the chosen lane BEFORE any candidate is scored; if the lane returns only half-chain dimers (AG-008) the gate fails and the lane is changed, not the threshold. Lane choice (D1): trimeric [VH,VL,HER2] submission if the live Boltz2 contract returns the trimer, else explicit per-interface pairs [VH,HER2] and [VL,HER2] (SC-010) with BOTH records mandatory per construct (BA-007; missing record = missingness, not zero). EV-1 structure prediction (Boltz2; local twin boltz 2.2.1 available under GPU lock if the platform lane fails), identical payload format for reference and candidates. EV-2 confidence: ipTM, complex ipLDDT, CDR-local mean pLDDT per record (0-1). EV-3 interaction energy: Prodigy dG (kcal/mol) on matched structures with identical chain_list grouping ['H','A'] / ['L','A'] (SC-011); report within-scorer candidate-minus-reference only (BA-002); optional ipSAE if PAE NPZ bundles are retained (BA-004 item 11). EV-4 retention metrics A-D (AG-009) on the trimeric/paired predicted complex with frozen thresholds; retention is a PASS/FAIL gate, not a ranking score (BA-006 v). EV-5 geometry/clash QC: heavy-atom clash count <2.2 A; Mol_Probity (remote) on predicted complexes; tm_align framework RMSD on per-chain extracted PDBs (first-chain-only semantics; SC-013). EV-6 RECOMMENDED TIER (conditional): Stability-Binding DDG on two-chain per-interface complexes, gated on the sign-convention control (SC-012, BA B2); Antibody_Prediction property screen {Thermal_Stability_Protbert, Thermal_Stability_ESM, Solubility_ESM, CDR_Prediction} (SC-014) - screens, not ranking evidence; humanness via OASis only if runnable (conditional), AntiBERTy blocked - report unresolved, never zeros. QC: Antibody_Numbering (property_name='AbNumber', explicit scheme) as independent pairing/mask cross-check (SC-014). Every metrics row carries units, direction, tool+version, construct/preparation ID, run ID (BA-002).",
  "interpretation",
  src(AGREC, SCC, BAREC, REF, CMP),
  "Boltz2 3-entity record semantics unverified (AG-008, SC-010, BA-001b); retention thresholds (dossier suggests all <4 A core contacts and >=90% of the <5 A set) are recommendations MAIN must freeze before seeing candidate scores; StaB-ddG sign unresolved; property screens unvalidated for HER2.",
  ["evaluation", "benchmark_comparison", "qc", "stability_endpoint"], MAIN, "info",
  "MAIN: implement EV-0 as a hard gate with the reference first; freeze lane, thresholds, clash cutoff and rank key in the run config before scoring; report A-D and per-record missingness in metrics.json.")

F("WF-009",
  "CONDITIONAL PRIORITY ORDER (not a forced winner). PRIORITY 1 = WF-A igdesign_codesign. Reasons: (i) it is the only branch that satisfies the task's fixed-1N8Z-complex reading with CDR backbones unchanged, so its scores are directly interpretable against the retention objective; (ii) highest adapter maturity - weights, env, recipe and the exact 1n8z example are verified on disk (SC-002), plus an active platform route (SC-001); (iii) cheapest resources (platform = no local GPU; local = ~2 min per 100 samples under the 3090 lock); (iv) internally comparable to run_001's construct (full ECD, same mask namespace) so the matched ladder applies without protocol amendment; (v) the empty run_002_igdesign_codesign scaffold already fits this name. PRIORITY 2 = WF-B agcdr_backbone_resample, run only if WF-A's ladder is validated and MAIN wants to discriminate 'sequence-limited' vs 'backbone-limited' hypotheses; it changes scoring conditions (non-comparable label) and carries void-output risk. PRIORITY 3 = WF-C ppiflow_hotspot, run if WF-A/B leave retention unresolved or a hotspot-conditioning discriminator is wanted; highest prep risk (IMGT-gapped framework PDB). If evidence cannot decide between WF-B and WF-C, run a BOUNDED discriminating pilot (small S, e.g. 8-16 samples, ladder-only endpoints) for the one whose prep validates first, rather than both in full. rfdiffusion_proteinmpnn (SC-005) replaces WF-B only if agcdr_diff fails. Shared GPU lock placement: only A-GEN (local fallback), B-SEQ/C-SEQ local runs, EV-1 local boltz twin and StaB-ddG local runs acquire /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock for bounded stages after checking CPU/RAM/GPU and sibling tasks; research, SP-0..SP-4, dedupe, metrics and all remote jobs run concurrently without the lock. CPU/RAM class: SP-*, EV-4/EV-5 metrics = light CPU; local igdesign = ~17.5 GB GPU + ckpt unpickle spike > free RAM (fp16 recipe mandatory); local boltz = GPU lock.",
  "interpretation",
  src(SCC, AGREC, BAREC),
  "Priority assumes the task is read as fixed-complex context; if MAIN/user decides CDR backbone movement is permitted (D5), WF-B rises in priority. Resource figures are scout-reported, not measured on this task.",
  ["generation", "evaluation", "run_id_allocation", "resource_scheduling"], MAIN, "info",
  "MAIN: execute WF-A first after EV-0 passes; decide WF-B/WF-C by the discriminator rule above; acquire the GPU lock only for the bounded local stages listed.")

F("WF-010",
  "OPEN MAIN DECISIONS TO FREEZE BEFORE EXECUTION (D0-D7). D0 antigen context: full deposited ECD (607-aa SEQRES, 581 modelled) vs Ab-SELDON 122-aa C486-607 crop - recommended FULL ECD (AG-006); the crop files are absent and REF15 is unavailable, so a construct-matched comparison is not reproducible here; label published-vs-new rows non-comparable with construct_scope stated (AG-005). D1 structure-lane semantics: trimeric submission vs explicit [VH,HER2]+[VL,HER2] pairs, decided by the EV-0 reference-first gate (AG-008, SC-010, BA-001b). D2 mask: (a) 47-position IMGT mask vs (a)+{H50,H59,L49,L53} (AG-007); declare once, never mask (b). D3 run ID/naming: populate run_002_igdesign_codesign vs new descriptive IDs (WF-007). D4 candidate count: the task's count is authoritative; proposal N=40 samples per branch, target >=8 verified unique candidates + reference per branch, with a cap so evaluation stays within (N+1) x 2 structure records + Prodigy pairs; MAIN confirms against the task's budget. D5 whether CDR backbone movement is permitted under 'fixed complex context' (decides WF-B/WF-C admissibility and their non-comparable labelling). D6 evaluation tool set: minimal tier mandatory (BA-004 items 1-6); Stability-Binding DDG IN only after the sign control (B2), otherwise OUT and reported as not run; ipSAE optional; Mol_Probity/tm_align recommended; humanness conditional (OASis) / AntiBERTy blocked. D7 benchmark_comparison.csv row plan (WF-012) and retention thresholds/rank key frozen before scoring. Also freeze: construct_scope labelling rule, provenance columns, and the rule that a favorable score cannot compensate for a violated constraint (reference.md criterion 2).",
  "interpretation",
  src(AGREC, SCC, BAREC, REF, TASK),
  "D0-D5 are decisions, not facts; the recommended defaults are evidence-backed but MAIN owns them. D4 count must not silently override the task's stated candidate count.",
  ["input_preparation", "evaluation_design", "mask_declaration", "run_id_allocation", "benchmark_comparison"], MAIN, "warning",
  "MAIN: write D0-D7 decisions with their rationale into the run config BEFORE any submission and record them in report.md; a later change is a protocol amendment that invalidates cross-batch deltas (BA-001g).")

F("WF-011",
  "INTEGRITY SYNTHESIS (three items, all with direct evidence this session). (1) BA RECORD: benchmark_analyst_record.json is directly readable; its CURRENT sha256 is 6b2211cc39672cdd5230fa6d03c704ac1e8d1b388da43eff93af120fd45bf29c, which AGREES with the unregistered local receipt (record_sha256 6b2211cc...) but DIFFERS from the natively registered digest 98e104fe2dcf792e682303d742a16943d92f212d0bc5787d53f7e0aa74e61356 recorded by the coordinator's assignment evidence (write_file, success). The file therefore changed after native registration; the receipt was written after the change. Content is valid JSON, 9 findings, worker monoclonal-benchmark-analyst, native_run_id sa-1-6f7568c3, status completed, parent sa-0-a5c08434 - consistent with the coordinator's observed native completion. (2) REFERENCE.MD DIGEST CONFLICT between workers: recomputation this session gives 8079220f98a363aec0c3feddd92e0104a30e02d39d7c937efa8ad4bf05d54309 (d-variant) for the authoritative benchmark file, matching SC-018 and the AG/BA artifact rows; the frozen assignment contract and AG-001's claim text carry the c-variant ...c7c93..., so AG-001's 'hashes match the assignment contract exactly' is correct for the task .md (7705b662... verified this session) but NOT for reference.md - AG-001 is internally inconsistent with its own artifact row. The task .md hash is intact. (3) Consequence for the portfolio: WF-008's retention target and all benchmark rows cite reference.md by the on-disk d-variant digest; MAIN must reconcile before publishing comparisons. No digest or run ID in this record is invented; all were recomputed or copied from receipts.",
  "artifact_observed",
  src(BA, BAR, REF, TASK, AGREC, SCC),
  "Why the BA record changed after registration is unknown (possible post-write edit by the worker or a re-save); the earlier 98e104fe bytes are not available on disk for diffing. Which reference.md digest is canonical cannot be determined from here (contract typo vs post-freeze file change).",
  ["integrity", "benchmark_comparison", "result_review"], MAIN, "warning",
  "MAIN: record BA identity as registered-98e104fe superseded by current-6b2211cc and register/accept the current digest (or recover the earlier bytes from native storage and diff) before importing BA findings into the ledger; reconcile the reference.md digest and re-freeze or accept on-disk.")

F("WF-012",
  "BENCHMARK_COMPARISON.CSV ROW PLAN (per BA-003 decision enum, extended with construct_scope per AG-005/AG-012). Columns: row_id, workflow_id, run_id, candidate_id, endpoint, value, unit, direction, tool, tool_version, construct_scope, preparation_id, reference_run_id, reference_value, delta_candidate_minus_reference, comparability, provenance. ROW GROUPS: (R1) comparable-matched-local rows - every candidate and the reference for Prodigy dG (VH-HER2 and VL-HER2 separately), ipTM, ipLDDT, CDR pLDDT, ipSAE if run, StaB-ddG if run; deltas computed only here, within scorer, in the scorer's units. (R2) source-reported-control-only rows - published Ab-SELDON REF15 REU values (best diversity -94.8663 run 6 from -49.6996; best random -92.6947 run 4 from -48.9576; all per-run values verbatim with JCIM DOI 10.1021/acs.jcim.5c01924 + Zenodo 15803983 + log-path provenance; endpoints FINAL_001_1n8z-frk-reduced_div6_000024.anarci / _ran4_000015.anarci); new-result fields EMPTY; comparability = non-comparable with construct_scope 'full ECD 23-629/SEQRES 607 (this run) vs 1n8z-frk-reduced C486-607 122-aa crop (published)'. (R3) non-comparable rows - any REU<->local pairing; WF-B/WF-C vs WF-A or run_001 (different scoring conditions, SC-003/SC-004/SC-005); run_001_platform vs run_001_antibmpnn_matched (BA-005). (R4) historical-context rows - run_001_antibmpnn_matched values (reference dG -8.7 VL / -10.2 VH; T001-C006 VH -11.4; T001-C007 VL -10.1; T001-C008 VL ipTM 0.808 vs 0.340) under their own run ID, provenance-labelled, no delta vs the new run. FIREWALL: published REU never enters new-result fields; prior local values never relabelled as new; missing values are blank/missing, never zero; derived Kd = exp(dG/RT) labelled derived. Note (AG-008/AG-012): run_001's local gains were measured on off-epitope half-chain dimer poses and must be annotated as such wherever they appear.",
  "interpretation",
  src(BAREC, REF, CMP, f"{RES1}/benchmark_comparison.csv"),
  "Row plan is a proposal; MAIN owns the final column set subject to the environment's benchmark format. The ran4 published delta differs by 0.0001 REU between source and recomputation (BA-003) - record, do not fix.",
  ["benchmark_comparison", "evaluation", "report"], MAIN, "info",
  "MAIN: adopt the column set and row groups, apply the decision enum to every row, and keep the REU firewall and construct_scope labels; leave run_001 files untouched.")

F("WF-013",
  "UNRESOLVED CONFLICTS AND NON-COMPLEMENTS BETWEEN WORKERS (explicit). (C1) reference.md digest: AG-001 claim (c-variant, 'matches contract exactly') vs SC-018 + recomputation (d-variant on disk); AG's own artifact row carries the d-variant (WF-011). (C2) run_001 residue-ID overlap interpretation: BA-006 treats the 0-6.2% as a possible numbering-frame artifact with undetermined cause ('if the corrected spatial procedure still yields 0%...'), whereas AG-008 established by reading the record PDBs that the numbering matched and the cause is the pairwise half-chain dimer lane (poses genuinely off-epitope) - the two are reconcilable only in that both demand a re-frozen contact set and reference-calibrated gate; AG-008 is the more complete causal account and MAIN should treat the LANE as the primary fix and the metric redesign as secondary. (C3) epitope set provenance: BA-006 describes the 19-residue <=5 A set as the 'historical dossier extraction (epitope_contacts.csv, fresh campaign)' and the 16-residue <6 A set as run_001's; AG-004 attributes the 19-residue <5 A set to derived/1n8z_analysis.json (dossier) and the 16-set to run_001 stage0's own 6 A implementation; they agree on the numbers and on 're-freeze once' but cite different files - MAIN should adopt ONE frozen source (recommended derived/1n8z_analysis.json, 19 residues <5 A, per AG-004) and record the choice. (C4) mask namespace: BA-004 item 1 cites run_001's Kabat mask (H31-35,50-65,95-102 / L24-34,50-56,89-97) as the reference edit window 'or the run's frozen equivalent', while AG-007 shows that mask exposes the H96 disulfide cysteine and edits IMGT-framework positions and recommends mask (a) - WF-006 adopts AG-007; BA-004's 'frozen equivalent' clause accommodates this. (C5) retention gate calibration: BA-006 proposes gating on candidate recall RELATIVE to the reference's own recall (e.g. >=50-70%) computed per record; AG-009 proposes absolute metrics A-D with frozen thresholds on the trimeric complex and requires the reference to pass A first. These are compatible if MAIN freezes BOTH an absolute reference pass criterion (EV-0) and a relative candidate criterion (EV-4) - but the numbers must be fixed after the calibrated reference value is seen and BEFORE candidate scores are read. (C6) BA-003's REU/Rosetta verification request to the scout is ANSWERED NEGATIVE by SC-015 (130 keys + 7 unavailable entries, no Rosetta) - resolved, not open; MAIN reports the REU endpoint blocked. (C7) IgDesign runnability: SC-002 verifies weights/env/recipe on disk but the historical arm-B igdesign campaign (run_001_platform) produced no VL-HER2 records - that is an evaluation-lane gap (BA-007), not evidence against the generator; both stand. No conflict was found between AG and SC on tool availability.",
  "interpretation",
  src(AGREC, SCC, BAREC, REF, CMP, f"{DOSS}/derived/1n8z_analysis.json", f"{RES1}/benchmark_comparison.csv"),
  "Conflict characterisation is this worker's reading of three records; MAIN adjudicates. C5 threshold numbers do not exist yet and must not be invented here.",
  ["integrity", "evaluation", "benchmark_comparison", "mask_declaration", "result_review"], MAIN, "warning",
  "MAIN: adjudicate C1-C7 in the run record with a disposition per item; adopt the single frozen epitope source (C3), the lane-first fix (C2), mask (a) (C4) and the two-level retention gate (C5); mark C6 resolved by SC-015.")

F("WF-014",
  "SCIENTIFIC BOUNDARIES AND NON-EXECUTED REASONS. No design, prediction, property or benchmark model was run, no job submitted or polled, no candidate data uploaded/downloaded, no software installed, no provider/profile/grant changed (research-only assignment). All interaction, confidence, retention and stability endpoints described in WF-002..WF-008 are PROSPECTIVE computational predictions, not verified findings; no experimental affinity or function exists for any candidate (BA-009 item 10). The published Ab-SELDON REF15 REU endpoint is not reproducible on this host (no PyRosetta; SC-015) and is reported as blocked, not approximated. Prodigy-on-Boltz2 is not REF15-comparable; published REU gains are vs the reduced Ab-SELDON complex context, while run_001's local gains were vs a predicted trastuzumab control on off-epitope dimer poses (AG-008). run_001 candidates are NOT carried into the new workflows: their mutations include positions outside mask (a) (H59 x7, L53 x23, L54 x15, L56 x4; AG-011 item 8) and would fail a mask-(a) verification; any re-evaluation of the 30 unevaluated run_001 candidates would be a separate, provenance-labelled step under the new frozen protocol with the reference re-scored in the same batch (BA-005). Variant specificity vs ERBB1/3/4 is untested (AG-011 item 7). ToolUniverse metadata was empty (SC-016) so tier-2 supplied no candidates; provider order Boltzmann -> ToolUniverse -> open source is a policy order, not an accuracy claim.",
  "interpretation",
  src(AGREC, SCC, BAREC, f"{IDX}/inputs/candidates.json"),
  "Boundary statement; no uncertainty beyond the cited findings.",
  ["generation", "evaluation", "benchmark_comparison", "result_review"], ME, "info",
  "antibody-workflow-scientist-v2: available for follow-up on any branch whose prep fails qualification (replacement qualification, protocol-amendment labelling); otherwise no further research is needed before MAIN execution.")

# ---- preserved BA findings, verbatim and unchanged ----
assert all(f["finding_id"].startswith("BA-") for f in ba_findings_verbatim)
findings.extend(ba_findings_verbatim)

record = {
  "schema_version": "2.0",
  "task_id": "task_001_her2_trastuzumab_interaction_optimization",
  "run_id": "pre_run_research_20261123",
  "phase": "research",
  "worker": ME,
  "native_run_id": "sa-0-3106166c",
  "parent_native_run_id": "sa-0-a5c08434",
  "status": "completed",
  "scientific_execution_performed": False,
  "findings": findings,
  "artifacts": [
    art(AG), art(AGR), art(SC), art(SCR), art(BA), art(BAR),
    art(REF), art(CMP), art(TASK),
    art(f"{DOSS}/derived/1n8z_analysis.json"),
    art(f"{DOSS}/derived/cdr_summary.json"),
    art(f"{DOSS}/sources/1n8z_deposited.pdb"),
    art(f"{DOSS}/sources/1n8z_sequence_report.txt"),
    art(f"{IDX}/inputs/reference_sequences.json"),
    art(f"{IDX}/inputs/candidates.json"),
    art(f"{IDX}/code/stage6_evaluate.py"),
    art(f"{RES1}/benchmark_comparison.csv"),
  ],
  "blockers": [
    {"stage": "integrity",
     "reason": "benchmark_analyst_record.json changed after native registration: registered sha256 98e104fe2dcf792e682303d742a16943d92f212d0bc5787d53f7e0aa74e61356 (write_file success) vs current on-disk 6b2211cc39672cdd5230fa6d03c704ac1e8d1b388da43eff93af120fd45bf29c (sha256sum this session); the local receipt benchmark_analyst_receipt.json (eef0eba6...) was never natively registered but its record_sha256 AGREES with the current bytes. The worker completed natively (sa-1-6f7568c3); the record content is valid and its BA findings are preserved verbatim in this record.",
     "owner": MAIN,
     "next_action": "MAIN reconciles the BA record identity: record registered-98e104fe as superseded by current-6b2211cc (or recover the earlier bytes from native storage and diff), register/accept the current digest, then import BA findings into the ledger. Cause of the post-registration edit is unknown; not evidence of fabrication."},
    {"stage": "benchmark_comparison",
     "reason": "reference.md digest conflict between workers: frozen assignment contract and AG-001's claim carry 8079220f...c7c93... (c-variant) but the on-disk authoritative file (and the task tooling copy) hash to 8079220f...d7c93... (d-variant; recomputed this session; SC-018; AG and BA artifact rows). One hex character differs at position 42.",
     "owner": MAIN,
     "next_action": "MAIN reconciles the canonical digest (re-freeze the c-variant contract or accept the on-disk d-variant) before publishing any benchmark comparison; record the decision in the run config."},
    {"stage": "evaluation",
     "reason": "Trimeric structure lane unresolved (AG-008 blocking): run_001's Boltz2 lane returned pairwise HER2+VH / HER2+VL dimers and even the unmodified reference scored 0/16 on the crystal epitope; SC-010 confirms pair scheduling 'including first-versus-rest'; BA-001(b)/BA-007 require per-chain records as a hard endpoint.",
     "owner": MAIN,
     "next_action": "MAIN runs the unmodified reference FIRST in the chosen lane (trimeric submission if the live contract returns the trimer, else explicit [VH,HER2] and [VL,HER2] pairs), requires non-zero crystal-epitope recall (AG-009 metric A, <5.0 A, 19-residue set) for the reference before reading any candidate score, and freezes the lane before candidate submission."},
    {"stage": "benchmark_comparison",
     "reason": "No Rosetta/REF15-capable route in the installed Boltzmann catalog (130 keys + 7 unavailable entries scanned negative) and no local PyRosetta: the Ab-SELDON REF15 REU endpoint stays blocked and all new interaction scores are non-comparable to published REU (SC-015; BA-003).",
     "owner": MAIN,
     "next_action": "Report the REU endpoint as blocked with SC-015 evidence; keep published REU rows source-reported-control-only with non-comparable labelling; never convert Boltz2/Prodigy/StaB-ddG into REU."},
    {"stage": "stability_endpoint",
     "reason": "Stability-Binding DDG sign-convention conflict (upstream negative=stronger vs copied local README opposite) leaves ranking direction unusable until a reference+control run verifies the deployed convention (SC-012; BA-009 item 2; BA blocker B2).",
     "owner": MAIN,
     "next_action": "MAIN scores the unmodified reference plus one known control variant first, verifies the sign on the returned CSV, freezes ranking direction before any candidate stability ranking; until then StaB-ddG stays optional and unranked."},
    {"stage": "generation",
     "reason": "epitope_abgen is permanently excluded for this campaign: prepared doc 6aff4f14ed8fe7fa991f8ad9 stays UNKNOWN and must never be resubmitted (SC-007).",
     "owner": MAIN,
     "next_action": "Keep excluded regardless of alternative-lane failures; treat doc 6aff4f14ed8fe7fa991f8ad9 as permanently unknown."},
    {"stage": "research",
     "reason": "ToolUniverse metadata empty (0 entries) this session; provider-order tier 2 supplied no candidates (SC-016).",
     "owner": MAIN,
     "next_action": "Note ToolUniverse unavailability in the run record; revisit only if a needed capability is missing from Boltzmann + verified local tools."},
  ],
  "child_returns": [
    {"worker": "antigen-researcher-v2", "native_run_id": "sa-0-13eeb670", "status": "completed",
     "record_path": AG, "sha256": art(AG)["sha256"]},
    {"worker": "antibody-tool-scout-v2", "native_run_id": "sa-2-70f8dcf6", "status": "completed",
     "record_path": SC, "sha256": art(SC)["sha256"]},
    {"worker": "monoclonal-benchmark-analyst", "native_run_id": "sa-1-6f7568c3", "status": "completed",
     "record_path": BA, "sha256": ba_rec_sha},
  ],
  "next_action": "Record written to /home/boltzmann10/.sci/cache/scratch/coord2_task001_research/workflow_scientist_record.json; receipt with sha256 at /home/boltzmann10/.sci/cache/scratch/coord2_task001_research/workflow_scientist_receipt.json. MAIN next actions in order: (1) reconcile the BA record identity (registered 98e104fe vs current 6b2211cc) and the reference.md digest (c- vs d-variant) before importing findings (WF-011, WF-013 C1); (2) run the EV-0 reference-first lane gate and freeze the structure-lane semantics (AG-008/AG-009, WF-008); (3) freeze D0-D7 in the run config (WF-010); (4) dispatch WF-A igdesign_codesign first after SP-1/SP-2 qualification (WF-002, WF-009), with WF-B/WF-C as conditional follow-ons; (5) adopt the benchmark_comparison.csv row plan with construct_scope and the REU firewall (WF-012)."
}

with open(REC, "w") as fh:
    json.dump(record, fh, indent=1, ensure_ascii=False)
    fh.write("\n")

rec_sha = hashlib.sha256(open(REC, "rb").read()).hexdigest()
with open(RCPT, "w") as fh:
    json.dump({"record_path": REC, "record_sha256": rec_sha}, fh, indent=2)
    fh.write("\n")

print(json.dumps({"files_modified": [REC, RCPT], "record_sha256": rec_sha,
                  "receipt_sha256": hashlib.sha256(open(RCPT, "rb").read()).hexdigest(),
                  "n_findings": len(findings), "n_ba_preserved": len(ba_findings_verbatim),
                  "ba_current_matches_receipt": ba_agrees_receipt}, indent=1))
