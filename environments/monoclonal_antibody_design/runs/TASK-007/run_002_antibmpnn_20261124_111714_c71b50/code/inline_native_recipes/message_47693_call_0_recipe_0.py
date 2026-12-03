import os, json, hashlib

task_dir = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"

assignment = """# Research assignment — task_007_huj3_gp120_fixed_framework_design

## Original user request (verbatim)
"Run /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_007_huj3_gp120_fixed_framework_design.md from /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/ end to end using antibody-specialist-v2, with parallel workflows where feasible. Benchmark against the corresponding task's benchmark folder. Read and follow ENVIRONMENT_SPEC.md and the relevant README files for configs, src, and results. Organize files accordingly and save the results under /home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/<run_id>/. Continue through execution, benchmarking, and result review."

## Task identity
- task_id: task_007_huj3_gp120_fixed_framework_design
- Task file: /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_007_huj3_gp120_fixed_framework_design.md (sha256 b24e936b1920f6ba67b20fb7f64a47ee41a6e2a310d75e8deb8093d7ab370f6d)
- Benchmark: /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_007_huj3_gp120_fixed_framework_design/reference.md
- Authorized task output root: /home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/
- Environment spec + READMEs: /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/{ENVIRONMENT_SPEC.md, README.md, MODELS_AND_TOOLS.md}; src/readme.md, results/README.md, benchmark/README.md, configs convention per ENVIRONMENT_SPEC.md
- Expected output format: antibody_design_bundle under 08_results/huj3_gp120_fixed_framework_design/<run_id>/ style (designed_sequences.fasta, property_predictions.csv, metrics.json, shortlist.csv, report.md + structures/residue maps/native calc outputs/logs)

## Native inputs (MAIN-verified 2026-11-24)
- Parent huJ3 VHH sequence (121 aa, sha256 ce830e00d9e6a76c1cffa87f4b1665ee8e654672d23029f604edc132044b5797):
  EVQLVESGGGLVQPGGSLRLSCAASGSIFNQYAMAWFRQAPGKEREFVAGMGAVPHYGEFVKGRFTISRDNSKNTVYLQMNSLRAEDTAVYYCARSKSTYISYNSNGYDYWGQGTLVTVSS
- inputs/7ri1.pdb fetched from RCSB (sha256 cec0def9febf98a82ec12b7df0fb6ee818c522784e47dcfc45ce79029a5eabf1): crystal structure of anti-HIV llama VHH J3 in complex with HIV-1 C1086 gp120. Chain A = gp120 (polymer entity 1, DBREF R4GRV3 resnum 44-492), chain B = J3 VHH (130 aa construct incl. AAAHHHHHH tag).
- IMPORTANT: the 7RI1 chain-B antibody is the LLAMA J3, NOT the humanized J3 parent. The task mandates preserving the SUPPLIED 121-residue humanized parent outside the edit masks; 7RI1 provides antigen context and a structural template, not the parent sequence.
- One-based parent positions: CDR1 analysis segment 26-33 = GSIFNQYA (full segment); CDR1 edit mask = 26-33 (whole segment designable). Full CDR3 analysis segment 94-110 = ARSKSTYISYNSNGYDY; CDR3 edit mask = {97,101,103,104,105,106} = K,I,Y,N,S,N; protected inside CDR3: 98-100 = S,T,Y (and 94-96, 102, 107-110 fixed). Parent length 121 must be retained.
- Antigen construct numbering must stay consistent between parent and candidate calculations (missing-residue treatment recorded).

## Evaluation endpoints (ONLY these three physicochemical properties)
- PD1 residue-volume descriptor, PD2 hydrophilicity descriptor (same segment boundaries for parent and candidates; coefficient table + normalization recorded; PD1/PD2 are signed physical-descriptor components, not A^3 volume or Kyte-Doolittle sum), PD3 net charge at declared physiological pH (benchmark convention: pH 7.4, elementary-charge units, theoretical segment charge).
- Segments: CDR1 26-33 and full CDR3 94-110, reported separately; mask-only vs full-segment kept separate. Whole-antibody descriptors optional, clearly labelled.
- Parent must be freshly calculated under identical conditions as candidates. Differences = candidate minus parent. No favorable cutoff declared for PD1/PD2/PD3; do not assume direction is beneficial.
- Benchmark reference implementation: peptides==0.5.0 (PD1_volume, PD2_hydro, charge pH 7.4) per benchmark comparison.md; published Fig 2c values (Sun et al. AntiBMPNN, Adv Sci 2025) are a labelled juxtaposition only — different sequences, so no matched replication claim. AF3 ranking_score vs any local predictor score must stay distinct endpoints.
- Input isolation: do not consult prior designed candidate sequences, historical rankings or precomputed outcome tables during generation/selection. Generated outputs frozen before independent evaluation.

## Local resources (verified)
- RTX 3090 24 GB (664 MiB in use), ~21 GB RAM total (~10 GB available). Conda: /home/boltzmann10/anaconda3.
- Relevant envs: proteinmpnn, abmpnn_gpu, igdesign (peptides 0.5.0), mlfold (peptides 0.5.0), struct-filter (boltz 2.2.1 + ckpt ~/.boltz/boltz2_conf.ckpt), rfantibody.
- GPU lock /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock; RAM lock shared_ram_stage.lock; acquire RAM then GPU non-blocking; release on exit/failure; never during research/polling; cooperative — wait if insufficient.
- Tool catalog export: research/tool_catalog.json (25 main-session entries; boltzmann/tooluniverse metadata unavailable in this session — open-source local tools are the executable route; Boltzmann plugin deferred tools were NOT activated in this session).

## Sibling precedents (same environment)
- task_005 run_001 AntiBMPNN fixed-backbone CDR redesign + task_005 run_002 IgDesign codesign packages exist under environments/antibody_design/{src,results,configs}; benchmark comparison.md for THIS task documents a prior local workflow (CDR1 via AntiBMPNN, CDR3 via ProteinMPNN, peptides 0.5.0 descriptors, Boltz-2 ipTM/pTM) — usable as METHOD precedent only; no candidate sequences/rankings may be consulted during generation/selection.

## Requested from research hierarchy
1. antigen-researcher-v2: 7RI1 identity/chain map confirmation (gp120 construct boundaries vs task, missing residues near interface), parent-vs-7RI1-chain-B relationship caveats, sequence-matched parent model strategy.
2. antibody-tool-scout-v2: tool fit/readiness for (a) fixed-backbone CDR redesign generators (ProteinMPNN local, AntiBMPNN, IgDesign CDR mode), (b) parent model building (IgFold/ESMFold/colabfold local? verify), (c) descriptor calc (peptides 0.5.0 in igdesign/mlfold envs), (d) optional structural scoring (Boltz-2 struct-filter). Exact versions/paths/entry commands.
3. antibody-workflow-scientist-v2: parallel workflow portfolio (2-4 distinct graphs) with endpoints, commands, inputs, controls, expected outputs, validation, same-operation alternatives. Distinctness must change a meaningful design/sampling/validation hypothesis.
4. monoclonal-benchmark-analyst: PD1/PD2/PD3 metric definitions and comparability rules vs published Fig 2c and vs benchmark comparison.md conventions; segment/mask scoping; what counts as legitimate comparison.
5. monoclonal-evidence-reviewer-v2: readiness verdict per workflow before MAIN executes.

## Constraints (from task + user)
- Preserve parent outside masks (incl. 98-100); length 121; canonical backbone frozen before design; record protected-position and coordinate-preservation checks as validity checks.
- Declare generation budget, sampling settings, selection rule, descriptor definitions, charge conditions BEFORE inspecting results.
- Keep generated outputs frozen before independent evaluator comparisons.
- Long calculations in persistent screen session with logging; record attach instructions. (Adapt to available runtime; if screen is unavailable, use nohup + logs and record.)
- Execution artifacts outside task-definition directory; preserve native inputs.
"""

os.makedirs(os.path.join(task_dir, "research"), exist_ok=True)
p = os.path.join(task_dir, "research", "RESEARCH_ASSIGNMENT.md")
open(p, "w").write(assignment)
import hashlib
print("written", p, hashlib.sha256(open(p,"rb").read()).hexdigest()[:16], len(assignment), "chars")
