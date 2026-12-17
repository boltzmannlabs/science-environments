# Models and tools

Scientific models are selected for the requested reaction, assembly and operating domain. The environment defines required operations; the run's capability registry records exact tool identifiers, versions, schemas, settings and limitations.

## Provider policy

In `agent_selected` mode, discover real executors through Boltzmann or ToolUniverse. A catalogue entry is not proof of an accessible backend or suitable combined capability. Do not install local predictive models, download their weights, train substitutes or patch inference as an automatic fallback.

The generic configuration contains a documented external-chemistry exception. The user's current platform-only pilot request excludes that exception: freeze and enforce this stricter request before initialization. `tools_specified` mode preserves the request's exact implementations and allowed providers; do not silently substitute another model.

Small Python scripts may prepare and convert inputs, map atoms/residues/chains, inspect coordinates and analyze real outputs. They cannot replace a scientific predictor or turn a descriptor into evidence of solubility, activity or catalytic mechanism.

## Required capabilities

| Operation | Capability and evidence needed |
|---|---|
| Reference and reaction resolution | Traceable sequence, biological assembly, reaction and mechanistic records; explicit uncertainty and mappings. |
| Backbone generation | Verified support for the requested assembly, catalytic motif and ligand/state representation; structural-integrity review of actual outputs. |
| Sequence design | Correct fixed/designable residue policy; identical sequence copies for a homodimer; independent sequence verification. |
| Folding and assembly assessment | Sequence-bound independent predictions, disclosed MSA/template/restraint information, applicable controls and geometry/interface checks. |
| Solubility and aggregation | Applicable prediction endpoints and controls; descriptors and aggregation hotspot counts alone do not establish solution behavior. |
| Operating-condition characterization | Distinct thermal, pH and other requested endpoints, with uncertainty and domain applicability. Tm, pH optimum and pKa are not interchangeable. |
| Catalytic chemistry | State-specific mapping, protonation, substrate stereochemistry, control-tested geometry and an applicable reaction calculation for claims that require it. |

Classical dynamics, geometry scores and predicted catalytic rates are adjuncts. None alone establishes a complete reaction mechanism, a free-energy barrier or experimentally measured activity.

## Execution evidence and review

Require actual invocation receipts, provider/job identifiers when available, raw outputs and hashed input/output bindings. Record unavailable versions instead of inventing them. Reviewers evaluate the artifacts and scientific applicability; their opinions cannot replace missing calculations or override a failed mandatory gate. Keep independent eligible work moving and report a partial outcome when a required capability remains unavailable.

See [runtime contracts](src/CONTRACTS.md#execution-evidence), [configuration](config/environment.yaml) and the [scientific specification](ENVIRONMENT_SPEC.md).

## Verified tool inventory (TASK-002 / `run_001_rfd2_mpnn_placer_20261203_093411_ddb46a`)

The following verified versions, commits and checkpoints were recorded during the `Denovo_2` (`TASK-002`) execution (local installs authorized explicitly by the user; weights and virtual environments are excluded from Git):

| Tool / Model | Role | Verified version / commit / checkpoint | Source / provider | Notes & validation status |
| --- | --- | --- | --- | --- |
| RFdiffusion2 | All-atom motif-scaffolding backbone generation | Commit `d365cbf4db3958814a9f8e4f6f94fa309dfebc2b`; checkpoint `RFD_173.pt` (SHA-256 `590e126057f780afc1249d29545f0f90635562b1a3df5aff013afcfc39c3d3c3`) | RosettaCommons/RFdiffusion2 (`files.ipd.uw.edu`) | Executed 200-step GPU denoising (103 aa + covalent `XTI`); requires ORI centering token and PyTorch `2.4.0+cu121` + DGL `2.4.0.th24.cu121`. |
| LigandMPNN | Ligand-aware fixed-position sequence design and sidechain packing | `s25_r010_t300_p.pt` (SHA-256 `f07140513f4d3797ebb3747e9afe869c676e15a37aae576dd1321ce65c0b8a11`) + `s_300756.pt` | Bundled via RFdiffusion2 `fused_mpnn` (`files.ipd.uw.edu`) | Executed on CPU (`T=0.1`, seed `4720`, 2 sequences, 6/6 catalytic identities verified). |
| Boltzmann `Protein_Structure_Prediction` | Independent sequence-only monomer fold prediction | Hosted service (job doc ID `6b12b1d9c6a4dbe3fbcefec0`) | Boltzmann MCP | Executed for `TASK002_des0` and `TASK002_des1`; `$0.00` additional service spend. |
| PLACER | Multistate covalent substrate-bound (`XTI`) and acyl-enzyme (`XAC`) ensemble prediction | Commit `7dc5563300e7143582d85636bdd413d4c7688e9a`; `networkx==3.4.2`; NVIDIA `SE3Transformer` | baker-laboratory/PLACER | Executed 50 + 50 CPU samples (`OMP_NUM_THREADS=8`, `--fixed_ligand`, `--ignore_ligand_hydrogens`, `--bonds`); required local fixed-ligand crop-centering patch in `modules/protocol.py`. |
| RDKit / SciPy / Biopython | Tetrahedral-intermediate conformer repair, geometry & Kabsch RMSD evaluation | RDKit `2024.3.5`, SciPy `1.13.1`, Biopython `1.83` (`.venv_rfd2`); Biopython `1.88`, PyYAML `6.0.4`, jsonschema `4.26.0` (`.venv-task002`) | Open-source Python | Preparation and analysis support only; not a scientific predictor. |
| ToolUniverse MCP | Structure/assembly/ligand reference verification (`1PPN`) | Connected MCP (`PDB_inspect_structure`, `RCSBData_get_assembly`, `PDBe_get_structure_ligands`, `RCSB_get_chemical_component`) | ToolUniverse | Used during `1PPN` motif and ligand verification. |

## Verified tool inventory (`TASK-003` through `TASK-006`)

Recorded from actual execution logs, run records, and provider job receipts across `denovo_3` through `denovo_6` (unlogged versions are marked `not recorded` rather than assumed):

| Task / Run | Tool / Model | Role | Verified version / identifier | Source / provider | Observed execution scope |
| --- | --- | --- | --- | --- | --- |
| `TASK-003` (`087ce0`) | RFdiffusion3 (`foundry`) | All-atom motif-scaffolding backbone generation | Model identifier `rfd3` (checkpoint version not recorded in log) | Local execution (`foundry`) | Generated 1 backbone (`187 aa`, seed `42`, 14 protected residues / 78 heavy atoms). |
| `TASK-003` (`087ce0`) | LigandMPNN | Ligand-aware fixed-position sequence design & repacking | `ligandmpnn` (exact checkpoint hash not recorded in log) | Local execution | Generated 2 sequences (`cycle 1`, seed `42`) + repacked complex. |
| `TASK-003` (`087ce0`) | Boltzmann `Enzymes` | Thermal stability (`Tm`), pH optimum, and solubility screening | `temberturetm-v1` (job doc ID `6b126896f7964700733123f9`) | Boltzmann MCP | Evaluated `des1` (`Tm = 37.33 °C`, `pH_opt = 8.43`, `solubility = 0.0888`); run stopped in `sequence_screen` review by HTTP 429. |
| `TASK-004` (`70c337`) | RFdiffusion | Backbone generation (`Base_ckpt`) | `base-ckpt` (`T=50`, seed `42`, length `200`) | Local execution | Generated `design_42` backbone + post-processed structure. |
| `TASK-004` (`70c337`) | LigandMPNN | Fixed-tetrad sequence design (`A25=N, A79=K, A135=Y, A180=N`) & repacking | `ligandmpnn` (`T=0.1`, seed `42`) | Local execution | Designed and repacked `TASK004_design_42_ligandmpnn_T0.1_seed42`. |
| `TASK-004` (`70c337`) | ESMFold | Independent sequence-only structure prediction | `esmfold` (version not recorded in log) | Hosted / local execution | Folded `design_42` (`pLDDT = 0.90`, `CA RMSD = 1.503 Å`) and `5AN7` control. |
| `TASK-004` (`70c337`) | OpenMM (`amber14` / `GBn2`) | Implicit-solvent apo structure minimization | `amber14-gbn2` (OpenMM version not recorded in log) | Local execution | Minimized `design_42` and `5AN7` control (`0` structural outliers). |
| `TASK-004` (`70c337`) | ProtoSS | Protonation state assignment | `protoss` (hosted service version not recorded) | Hosted / local execution | Protonated `design_42` and `5AN7` control complexes. |
| `TASK-004` (`70c337`) | PySCF | Gas-phase retro-aldol DFT reaction energetics | `B3LYP/def2-SVP` (PySCF version not recorded in log) | Local execution | Completed gas-phase retro-aldol energetics JSON (`art013`). |
| `TASK-005` (`26bb31`) | RFdiffusion | Separate cohort backbone generation (Array A `BH32.14` & Array B `BH1.8`) | `base-ckpt` (`T=50`, seed `42`) | Local capacity-gated execution | Completed 50-step scaffolds for Array A (`479.21 s`) and Array B (`256.34 s`); stopped before sequence design (`awaiting_sequence_preparation`). |
| `TASK-006` (`1eeff7`) | OpenMM (GPU) | Classical MD equilibration & production (`Des27`, `Des27.7`) | `openmm-gpu` (exact build not recorded in state JSON) | Local GPU execution | Executed 1,564 invocations; paused at 49 GPU-h ceiling inside `npt100` equilibration (`0` production steps). |
| `TASK-006` (`1eeff7`) | Q6 (`Qdyn6p`) | Empirical valence bond (EVB) reaction-profile engine | `Qdyn6p` (4-rank MPI) | Local CPU MPI execution | Completed 500-step startup benchmark (`17.80 s`, `exit_code: 0`); `0/120` EVB production trajectories completed. |
