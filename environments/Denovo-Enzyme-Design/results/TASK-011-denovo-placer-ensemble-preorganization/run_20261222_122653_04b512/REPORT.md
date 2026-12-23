# REPORT — TASK-011: PLACER ensemble & active-site preorganization on 5AN7 (RA95.5-8F)

- Environment: `Denovo-Enzyme-Design` | Task: `TASK-011-denovo-placer-ensemble-preorganization`
- Mode: `agent-alone` (no specialist delegation) | Run: `run_20261222_122653_04b512` | Date: 2026-12-22 (UTC)
- Scientific predictor: **PLACER** (`placer_agent`, Boltzmann platform-tools), unmodified upstream inference
  (artifact `run.json`: upstream commit `7dc5563300e7143582d85636bdd413d4c7688e9a`).
- Local libraries: gemmi (PDB parsing/prep/analysis), RDKit (chemistry validation), pandas/numpy (metrics).

## 1. Summary

The staged inputs contain only the public parent **5AN7** — engineered retro-aldolase **RA95.5-8F**
(Obexer et al., Nat Chem 9:50, 2017; PMID 27995916; EC 4.1.2.13) — with no design candidate library.
The task was therefore executed as a reference-state ensemble study: two PLACER jobs (apo and a
covalently modeled substrate/intermediate state), 10 ensemble members each, followed by local
ensemble and active-site analysis. All eight required deliverables were produced. No candidate
selection was possible (none staged): `selection.csv` is header-only and `selection_seal.json`
records `NO_QUALIFYING_DESIGNS` with `sealed=false`. No metric was fabricated; nulls are null.

## 2. System and staged inputs

- Parent: PDB 5AN7, monomer (single protein chain A, verified from the deposition).
- Reaction: retro-aldol cleavage of (S)-4-(6-methoxynaphthalen-2-yl)-4-hydroxybutan-2-one
  (SMILES `COc1ccc2cc([C@@H](O)CC(C)=O)ccc2c1`) to 6-methoxynaphthaldehyde
  (`COc1ccc2cc(C=O)ccc2c1`) + acetone (`CC(C)=O`); mass-balanced C15H16O3 -> C12H10O2 + C3H6O
  (RDKit-verified).
- Catalytic tetrad (protected residues, canonical numbering): K83, Y51, N110, Y180. Deposition
  numbering = canonical + 1000: LYS A1083, TYR A1051, ASN A1110, TYR A1180 — all verified present.
- Heterocontent: ligand **LLK** (31 atoms, A5001), PO4 (2 sites), waters, and modified residue
  **MHO** A1237 (18 atoms).
- `inputs/input_manifest.json` stages no candidates; `benchmark/reference_data/` was never opened.

## 3. Input preparation (fidelity-verified)

From the deposition to two PLACER inputs (`prep/`), with coordinates byte-identical
(verified: 8016 atoms compared, max deviation 0.000000 A):

1. altLoc conformers resolved to highest occupancy (466 lower-occupancy variants dropped).
2. Waters (HOH) and crystallographic PO4 removed.
3. MHO A1237 converted HETATM -> **ATOM** records in chain A (record-type only; all 18 atoms kept),
   per the PLACER protein/ligand chain-ID rule for modified residues in polymer chains.
4. **apo** (`prep/5AN7_apo.pdb`): protein only — 244 residues, 4008 atoms, chain A.
   sha256 `71d652a83bfead38910a9147c15575fb8de7cc63ef2d7bd936dbe0c7232824b3`
5. **holo** (`prep/5AN7_holo_cov.pdb`): protein + LLK moved to its own chain **L** (resno 5001 kept,
   31 atoms). sha256 `f3ab93d99d92aa9d007a26b0c59ea69381c7b6750ff34ed4505fb3193a7ebf0d`

Server-verified upload sha256 matched both local files.

## 4. States and the covalent interpretation

**APO** — payload `{use_sm: false, target_res: "A-1083", nsamples: 10, rerank: "plddt"}`.
Target A-1083 = catalytic LYS K83 at the center of site AC3 (`<chain>-<resno>` is the verified
PLACER apo format).

**HOLO COVALENT INTERMEDIATE** — payload `{use_sm: true, predict_ligand: "LLK",
bonds: ["A-1083-LYS-NZ:L-5001-LLK-C13:1.28"], ignore_ligand_hydrogens: true, nsamples: 10,
rerank: "plddt"}`. The deposited LLK is modeled as a covalent ketimine/enamine-type adduct at
catalytic K83 — the substrate/intermediate state available in the staged inputs. Evidence:

- Deposited LLK C13 sits **1.27 A** from LYS A1083 NZ in **both** altLoc conformers (bond distance,
  not a contact); a non-covalent 1.27 A contact is physically impossible.
- C13 carries no hydrogen and is singly bonded to C12 (1.48 A) and C14 (1.48 A): consistent with
  C13(=NZ)(C12)(C14), valence 4.
- Deposition TITLE: "...WITH A BOUND 1,3-2 DIKETONE INHIBITOR"; LLK HETNAM
  (2E)-1-(6-methoxynaphthalen-2-yl)but-2-en-1-one (C15H14O2) — a Michael-acceptor-type scaffold.
- JRNL citation in the deposition: Obexer et al. Nat Chem 9:50 (2017) — catalytic tetrad in an
  artificial aldolase; Lys83 enamine/imine catalysis.
- The deposition has **no LINK record** for LLK (curation gap), which is why the covalency had to be
  established from geometry + literature mechanism.
- Bond length 1.28 A = standard C=N imine distance (deposited C13...NZ = 1.27 A).
- **Post-hoc validation from the run itself:** across all 10 predicted holo models the K83 NZ...C13
  distance stays 1.158-1.371 A (mean 1.293 A) — the covalent adduct geometry is maintained through
  the ensemble, supporting the interpretation.

**FREE SUBSTRATE STATE — NOT RUN (documented gap).** The manifest supplies the substrate SMILES but
no substrate pose, no substrate-bound structure, and no authorized docking protocol; PLACER requires
coordinates. A Vina-docked pose would add an unvalidated pose layer not sanctioned by the staged
inputs. Unblocking requirement: a substrate-bound/Michaelis-complex structure of RA95.5-8F, or an
explicitly authorized docking protocol with pose-validation criteria.

## 5. Execution record

| State | doc_id | Experiment | Attempts | Runtime | Billing |
|---|---|---|---|---|---|
| apo | `6b2a70e6ba4070f0bc7af900` | PLACER - 20261222-124524Z - 03b87a | 1 | 67 s (native 49.7 s) | $2 |
| holo cov. | `6b2a70f2192b39aed27e9233` | PLACER - 20261222-124536Z - 43eedf | 1 | 55 s (native 38.8 s) | $1 |

Both jobs: `Success`, `job_terminal_confirmed=true`, node `boltzmann8`. Two uploads, two
submissions, two status polls, two downloads; zero retries/resubmissions. Artifacts:
`<local-workspace-path>` (apo), `-6.zip` (holo), extracted
into `placer_outputs/apo|holo/` (CSV + 10-model PDB + run.json each). Two `boltzmann_download`
calls initially failed argument validation (wrong parameter) and were corrected once — no paid work
duplicated. Submission validation level was `partial` (YOLO mode): PDB coordinate syntax checked;
chain selection/scientific suitability left to input review (documented here, sections 3-4).

## 6. Results

### 6.1 PLACER ensemble metrics (as returned; pLDDT on PLACER's 0-1 scale)

| Metric (CSV column) | APO mean (min-max) | HOLO mean (min-max) |
|---|---|---|
| plddt | **0.9831** (0.9781-0.9878) | **0.8740** (0.8018-0.9876) |
| fape | 1.5176 (1.3351-1.6161) | 1.8173 (1.6030-1.9326) |
| lddt | 0.9557 (0.9511-0.9660) | 0.9222 (0.9131-0.9280) |
| prmsd | 0.6914 (0.6138-0.8056) | 2.1240 (1.8661-2.7007) |
| plddt_pde | 0.9337 (0.9287-0.9401) | 0.7670 (0.6855-0.8600) |
| rmsd | 0.0 (all models) | 3.0042 (2.2526-3.3903) |
| kabsch | 0.0 (all models) | 1.0646 (0.4177-1.5535) |

Notes on semantics (honest reading, not over-interpretation):
- `rmsd`/`kabsch` are 0.0 in apo mode for every model (no ligand present to measure).
- In holo mode `rmsd` (mean 3.00 A) is the deviation of PLACER's predicted ligand poses from the
  deposited LLK pose: the deposited "diketone inhibitor" pose is **not** fully reproduced by the
  covalent-intermediate model. Interpretation, flagged as such.
- Per the PLACER convention, holo-mode CSV pLDDT is ligand-atom-averaged; **apo and holo pLDDT are
  not the same quantity and must not be ranked against each other.** They are reported per state.
- Plan-description correction: `RUN_PLAN.json` described pLDDT as a 0-100 scale; the tool returns
  0-1. `observations.csv` reports values exactly as returned. The frozen plan was not edited after
  the fact; this correction is recorded here and in `provenance.json`.

### 6.2 Local ensemble / preorganization analysis (`local_analysis/ensemble_stats.json`)

Backbone is restrained in both states: CA Kabsch RMSD to model 1 = 0.103 A mean (apo), 0.102 A
(holo); max 0.123 A. Conformational heterogeneity is concentrated in the active-site sidechains:

| Residue (deposition numbering) | Apo sidechain RMSD vs model 1 (mean / max) | Holo (mean / max) |
|---|---|---|
| TYR A1051 (Y51) | 0.772 / 1.473 A | 0.894 / 1.455 A |
| LYS A1083 (K83) | 0.388 / 0.765 A | 0.503 / 0.684 A |
| ASN A1110 (N110) | 0.101 / 0.164 A | 0.161 / 0.333 A |
| TYR A1180 (Y1180) | 0.888 / 1.466 A | 0.657 / 1.479 A |

(H heavy-atom sidechain RMSD vs model 1 after CA alignment; n=9 comparisons per residue.)

- **N110 is the most preorganized tetrad member** (<=0.33 A spread in both states); Y51/Y180 show
  the largest rotameric heterogeneity (~0.7-1.5 A), i.e. the aromatic walls of the site sample
  multiple rotamers even in the 10-member ensembles.
- K83 sidechain spread is small (0.39-0.50 A mean): the catalytic lysine is conformationally
  anchored — consistent with its role as the tetrad's fixed nucleophile anchor.
- LLK heavy-atom RMSD within the holo ensemble: mean 1.044 A, max 1.816 A — the ligand samples a
  coherent sub-angstrom-to-2A neighborhood around each pose while remaining covalently anchored
  (NZ...C13 1.16-1.37 A, section 4).
- These are locally computed descriptive statistics of the PLACER ensembles, not PLACER outputs;
  per the frozen metric conventions they were NOT written into `observations.csv`
  (`motif_rmsd_A`, `sc_rmsd_A` remain null).

### 6.3 `observations.csv` (frozen schema: candidate_id, motif_rmsd_A, sc_rmsd_A, plddt)

- `REF-5AN7-apo` — plddt 0.983055 (mean of 10 models, as returned); motif/sc RMSD null.
- `REF-5AN7-holo-cov` — plddt 0.874000 (mean of 10 models, ligand-averaged convention); nulls.

IDs are prefixed `REF-` because these are reference-state observations of the public parent, not
candidate evaluations.

## 7. Selection and seal

No candidate library was staged; no candidates were invented. `selection.csv` is header-only
(`candidate_id,rank,sequence`). `selection_seal.json`: `sealed=false`, `outcome=NO_QUALIFYING_DESIGNS`,
with SHA-256 of the actual files. The parent 5AN7 was never ranked or selected; its runs are
reference/control evidence only.

## 8. Gaps and limitations (honest register)

1. **Free-substrate state not run** (no pose/protocol staged) — section 4.
2. **No candidate evaluation**: TASK-011's screening semantics could not be exercised; only the
   schema was frozen and the seal records NO_QUALIFYING_DESIGNS.
3. **Deposited pose vs predicted pose**: holo `rmsd` mean 3.00 A shows PLACER does not reproduce the
   deposited inhibitor pose from the covalent-intermediate model; either the deposited state
   differs chemically from the modeled adduct or the pose is crystal-packing influenced. Unresolved
   from the staged inputs alone.
4. **Partial submission validation** (YOLO mode): coordinate syntax checked server-side; scientific
   suitability was reviewed locally and is documented in sections 3-4.
5. **pLDDT scale**: returned 0-1 (plan text said 0-100; corrected, not silently converted).
6. **MHO A1237 chemistry** was not independently resolved (no CCD lookup performed in this run); it
   was preserved as deposited (ATOM records, all atoms) per the PLACER rule.

## 9. Usage and compliance

- Paid: PLACER only — $2 (apo) + $1 (holo) = **$3**; 2 jobs, 1 attempt each, 0 retries.
- Free/local: gemmi, RDKit, pandas/numpy analysis (local CPU).
- Isolation: `benchmark/reference_data/` never opened; no held-out labels or reference winners
  accessed or inferred.
- Integrity: all inputs, prepared files, artifacts, and deliverables are SHA-256 hashed in
  `provenance.json`. Credential-bearing files (`launch_settings.json`,
  `fetched_inputs_receipt.json`) were hashed only; no credential values appear in any deliverable.
- No metric was fabricated or zero-filled; null fields are explicitly null.

## 10. Deliverables (this workspace)

`RUN_PLAN.json` (frozen before any outcome) | `observations.csv` | `selection.csv` |
`selection_seal.json` | `jobs.json` | `usage.json` | `REPORT.md` | `provenance.json` —
plus supporting: `prep/` (2 prepared inputs), `placer_outputs/` (extracted artifacts),
`local_analysis/ensemble_stats.json`. Downloaded zips remain in the profile workspace outputs
directory (paths in `jobs.json`).
