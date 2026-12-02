# EVALUATION READY CHECKPOINT v2.1 — Task001 HER2/trastuzumab matched evaluation

Execution analyst sa-0-b18d516e, 2026-11-19. THIS TURN = input preparation + checkpoint
correction ONLY. **No GPU/model load/inference/predict, no installs, no generation, no MCP,
no re-downloads, no heavy submission occurred this turn.** v1 preserved byte-exact at
`EVALUATION_READY_CHECKPOINT.v1.md` (sha256 60f6730ab4154b3bc1bc727fdfef069d585baf63250fdf69443f957a46b66ea2)
and prep-v1 artifacts checksum-archived under `runs/run_001_antibmpnn_local_pilot/evaluation/prep_v1_archive/`
(8 data files, `sha256sum -c` verified OK).

## INPUT DEFECT FOUND AND FIXED (independent source audit, this turn)

Prep-v1 YAMLs omitted `msa`, relying on "no msa field = no MSA". **That was wrong**: boltz
2.2.1 `schema.py` (~L1112) defaults a MISSING msa field to `0` (auto-generate), and
`main.py` (~L601) raises `RuntimeError: Missing MSA's in input and --use_msa_server flag
not set` for `msa_id==0` without the server flag. Only `msa: "empty"` maps to `msa_id -1`
(single-sequence). **All 5 YAMLs regenerated with `msa: empty` on every protein chain**;
sequences/pairings untouched (only prep data regenerated, no sequence generation).

## 1. Prepared Boltz input YAMLs (5, actual files, matched single-sequence protocol)

Construct per file: chain A = HER2 full 607-aa deposited construct (S8
`HER2_construct_seqres_607aa`), chain H = VH 120 aa, chain L = VL 107 aa. **Matched
protocol across all 5**: `version: 1`; every protein carries `msa: empty` (parser msa_id
-1, single-sequence, no MSA server flag); no `templates`; no `constraints`; no properties.

| File | file sha256 | pair sha256 (H|L) |
|---|---|---|
| inputs/ref_trastuzumab_full607.yaml | c390b7cb5527d1965f25ebe299c4ad4ceaad4b7ec91c4b1c8b7cc604cbc077bc | reference (S8 VH/VL) |
| inputs/t001r2-c01_full607.yaml | ff99266af79ed1a2111df4f76259984c29b1dd405705fa8c75377c70f9809973 | fdadd5e7347d41e711c8901f2460ea8e7cb984ee09b07de4a58e1f0186aec8cc |
| inputs/t001r2-c02_full607.yaml | a56f61153fcd1fd8c335050a389cff534a5271682d1cc69011cdb10884dcfc1d | 1b07322021d281544155b3718b4ce74c109218d4099efc9ad3b88a0c04e9e804 |
| inputs/t001r2-c03_full607.yaml | 12b5da371482c96720c5d6577a939c7410a64278d51b9623830bf67cd4169213 | 0ddf17cb03368ccd0d7c90a596b77aed517c00144fe9b23464ba7258e78b9f50 |
| inputs/t001r2-c04_full607.yaml | e47b26d6a0d163419c1ada8c75a4a3589daeb431c0d4e64e9ef72d96a156d640 | 7294d09a4d6ec2cb4d2d6e66ad29cb211dfc5a0ded7a5a97a7ea4710c26f1385 |

Candidate H/L from `generation/antibmpnn_local_run2/pairs_manifest.json`; all four pair
sha256 match `candidate_id_registry.json` AND the operator frozen list (computed).
Full hash list: `verification/sha256_inputs_and_maps.txt`; manifest with per-file sha256:
`inputs/INPUT_MANIFEST.json` (sha256 4ab8bd988c65ede5227ac785b141cc31c53130029888fb18029594a2d4cf52ef).

## 2. Official-parser validation (installed boltz 2.2.1, cheap, no model/GPU)

`code/parser_validate.py` (sha256 0b34eb495ec76ddecb2263118c4ec9ebc1dcf664c7c137aa953888afa8627ff2)
ran `parse_yaml(boltz2=True)` on all 5 YAMLs with cached `~/.boltz/ccd.pkl` + `mols/`.
Result (log `verification/parser_validation.txt`, sha256
da229501a025634c634211a18dc173e6d3aa4098fead3c43eebbd49b4c7856bc): **5/5 files — exactly
3 protein chains [(A,607),(H,120),(L,107)], all msa_id == -1, exit 0.** Parser prints its
single-sequence advisory ("predictions will be suboptimal without an MSA") — expected,
protocol is deliberately matched single-sequence.

Prep driver: `code/prepare_inputs.py` (sha256
f07ca64ea054b03da338bd4e00454454bd432fa7e070ee0d46801eca943dee90), 11/11 checks PASS,
exits nonzero on any failure; report `verification/prep_verification.json` (ok:true; sha256
b1188362751f320444d57a81826d6263ad288d05f3a88e5472f88025a5b5e3b7).

## 3. Verified sequence relationships (computed, not assumed)

Source-of-truth PDB (read-only, never modified):
`/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched/inputs/1n8z.pdb`,
sha256 verified = ed934d36503335c6764b08880f9e50933d99eb13b9bf145339cfcaee150eb21e before use.

- SEQRES chain C = 607 aa, byte-identical to S8 full607.
- Chain C observed protein residues = 581; all (int, ' ') in 1..607, no dups; every observed
  residue identity == full607[dep_pos-1] (581/581).
- **Unobserved/gapped deposited positions (26, computed)**: 102–110, 303–305, 361–364, 581–590.
- Prepared S1 chain A: contiguous 1..581; sequence == deposited C observed order-exact
  (581/581); position-wise subsequence of full607 at exactly the observed deposited positions.
  (An early greedy substring probe's False was a flawed test, superseded by per-position check.)
- S1 chains H (120 aa) / L (107 aa) == S8 VH/VL == S8 observed-in-1N8Z fields.

## 4. Residue maps (2 JSON files, round-trip verified programmatically; unchanged v1→v2)

- `maps/map_full607_to_depositedC_to_uniprot.json` (sha256
  a20bb071e5763cc90b6fbfef6e0fc6deb1b074178268a97570756ab71a581612): predicted FULL607
  positions map DIRECTLY to deposited C 1..607 (identity), then UniProt P04626 via +22
  (C1 = P04626 23; C607 = P04626 629). Single interval, no exceptions; round-trip PASS.
- `maps/map_preparedA581_to_depositedC.json` (sha256
  363f9fff34abdd3abd674f4d14a22bd3e057c506e74c048c14c7cba9561bf586): run-length intervals
  A1..581 → deposited C, for prepared-reference-coordinate comparisons ONLY; 581-entry
  expansion == observed deposited set; round-trip PASS.

## 5. boltz 2.2.1 CLI verification (actual, this session)

`boltz predict --help` run via `/home/boltzmann10/anaconda3/envs/struct-filter/bin/boltz`;
durable operator snapshot `execution/contract-snapshots/boltz-predict-help.txt` (sha256
8383550a8dfceb7cb96045a29a5cf069f8ecc85da992444b80f89fe9398a5354, verified identical);
copy also at `evaluation/verification/boltz_predict_help.txt`. Version 2.2.1 confirmed via
importlib.metadata. Resolved flags (from help, not guessed): `--out_dir`, `--cache`
(default ~/.boltz), `--model boltz2` (default), `--recycling_steps` (3), `--sampling_steps`
(200), `--diffusion_samples` (1), `--seed`, `--output_format pdb|mmcif` (default mmcif),
`--write_full_pae` (default True), `--max_parallel_samples`, `--accelerator`, `--override`.
Do NOT pass `--use_msa_server` — matched single-sequence protocol is enforced by `msa: empty`.

## 6. Conditional gaps (next GPU turn)

1. `boltz predict` per YAML (reference pilot FIRST, then C01–C04 one at a time); record argv verbatim.
2. Scoring: per-chain/per-region pLDDT (local CDR confidence via `inputs/cdr_position_map.json`
   + run2 mask), interface PAE (H-A, L-A, H-L separately) from `--write_full_pae` npz,
   honest geometry/contact checks, Prodigy ΔG/KD as model estimate.
3. Epitope/pose retention mapping through §4 maps (map1 for predicted full607 contacts;
   map2 only for prepared-reference-coordinate comparisons).
4. Per-complex result records with input/output hashes and argv.

## 7. Unchanged constraints

Reference pilot first; ONE heavy local process at a time (single RTX 3090; ~4.6 GB in use
at v1 check — re-check before launch); no OOM (memory-bounded, single sample first); no
duplicate jobs; flock serialization if contended; no new generation (pilot closed at 4
eligible pairs); AntiBERTy / OASis / PyRosetta-REU remain blocked/unavailable — reported as
missing, never substituted. Missing endpoints stay missing; explicit empty shortlist if no
candidate qualifies.

## 8. Explicit statement

No heavy submission, GPU job, model load, inference or installation occurred in this
preparation turn. Only local data-prep scripts, `--help`, sha256sum, and read-only parser
inspection/validation were run (three heredoc patch commands were flagged by security scan
and auto-approved by smart approval; no denial occurred, nothing was bypassed).
