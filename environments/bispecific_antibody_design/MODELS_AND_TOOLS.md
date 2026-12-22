# Models and Tools

Select methods by the task's molecular state, permitted edits and required observable. The tools below define candidate routes for bispecific design and assessment; their integration and end-to-end scientific execution in this environment remain pending.

## Design and assembly

| Tool | Scientific role | Use requirement |
|---|---|---|
| [BindCraft2](https://github.com/PacesaLab/BindCraft2) | Optional constrained binding-arm generation/redesign | Preserve antibody-domain identity and assigned head/target maps; shared-sequence multitarget optimization requires separate assembly assessment |
| [RFantibody](https://github.com/RosettaCommons/RFantibody) | Antibody/nanobody component generation | Separate target runs produce components that must be assembled and evaluated |
| [BoltzGen](https://github.com/HannesStark/boltzgen) | Structure-conditioned antibody/nanobody design | Declare scaffolds and editable positions; multichain inputs require explicit head assignment |
| [IgGM](https://github.com/TencentAI4S/IgGM) | Arm-level sequence/structure generation | Verify scaffold identity and protected-region preservation |
| [LICHEN](https://github.com/oxpig/LICHEN) | Common-light-chain generation conditioned on two heavy chains | Treat this as a declared architecture extension; it addresses a different objective from CH1–Cκ interface redesign |
| [Rosetta/PyRosetta](https://github.com/RosettaCommons/rosetta) | Linker modeling, mutation scoring, docking, relaxation and multistate interface design | Specify positive/competing states, edit masks, fitness definitions and compatible protocol versions |
| [Biopython](https://biopython.org/) with task-specific scripts | Construct sequences, residue/head maps, state registries and structural comparisons | Preserve full connectivity and sequence lineage; assembly scripts remain to be implemented |

Architecture-only comparisons retain their supplied recognition domains. Optional arm generation follows the task's declared sequence-design branch and uses matched recalculated controls.

## Prediction and evaluation

| Tool / protocol | Role | Comparison boundary |
|---|---|---|
| [ColabFold/AlphaFold2](https://github.com/sokrypton/ColabFold), [Boltz-2](https://github.com/jwohlwend/boltz) | Construct/complex modeling and prediction-confidence analysis | Record chain/domain selections and predictor identity; confidence is a supporting measurement |
| [HADDOCK](https://github.com/haddocking/haddock3) | Restraint-informed docking | Source-era and current versions remain separate baselines unless equivalence is established |
| [InterfaceAnalyzer](https://docs.rosettacommons.org/docs/latest/application_documentation/analysis/interface-analyzer) | Interface energies, burial and packing-related assessment | Define chain groups and verify behavior for the chosen molecular format |
| [Biotite SASA](https://www.biotite-python.org/latest/apidoc/biotite.structure.sasa.html), [FreeSASA](https://freesasa.github.io/) | Surface exposure and interface burial | Preserve atom selections, units, probe/radii settings and the total-versus-half-area convention |
| [ipSAE](https://github.com/DunbrackLab/IPSAE) | Interface-confidence assessment from compatible prediction outputs | Use explicit intended head/antigen selections; retain PAE and residue maps |
| [DockQ](https://github.com/wallnerlab/DockQ) | Reference-based interface accuracy | Requires a suitable reference and verified chain mapping; model self-consistency is a separately labeled endpoint |
| [flex ddG](https://github.com/Kortemme-Lab/flex_ddG_tutorial) | Interface mutation effects and pairing-state scoring | Source Task 003 fixed-backbone scoring and flex ddG are distinct methods |
| [HBNet](https://docs.rosettacommons.org/docs/latest/scripting_documentation/RosettaScripts/Movers/movers_pages/HBNetMover) | CH1–Cκ interaction-network design | Evaluate intended and crossed interfaces with matched controls |
| [Rosetta multistate design](https://docs.rosettacommons.org/demos/latest/protocol_capture/multistate_apl/README) | Fc heterodimer design with competing states | Historical protocol capture requires a compatible revision and validated state setup |
| [GROMACS / WHAM](https://manual.gromacs.org/current/onlinehelp/gmx-wham.html) | Reference PMF calculations and trajectory observables | Retain sampling, histograms, convergence and uncertainty evidence |
| [gmx_MMPBSA](https://valdes-tresanco-ms.github.io/gmx_MMPBSA/dev/) | MM/GBSA on declared component groups | Match topology/force-field conversion, frame selection and the source partner partition |
| NumPy, SciPy and pandas | Metric aggregation, correlations, uncertainty and comparison tables | Preserve eligible-row masks, score direction and evaluated counts |

Boltz-2's small-molecule affinity output is not an antibody-affinity endpoint. A SASA value, confidence score, docking score or MM/GBSA estimate cannot substitute for another method's published observable.

## Task routes

| Task | Reference route | Permitted extension |
|---|---|---|
| 001 | Verify tandem panel → model/dock binary states → umbrella sampling → WHAM | New declared domain orders/linkers assessed against recalculated controls |
| 002 | Verify eight architectures → model/dock → selected-model MD → RMSD/MM/GBSA | Matched architecture variants with explicit analysis selections |
| 003 | Verify C225 variants → source-compatible mutation scoring → frozen comparison | Allowed EGFR-arm edits with preserved MET/assembly context |
| 004 | Verify CH1–Cκ states → HBNet where designing → flex ddG → frozen panel comparison | New constant-interface sequences inside the declared edit mask |
| 005 | Verify Fc template/states → multistate design → relaxed competitors → structural evaluation | New CH3 interfaces with retained negative-state provenance |

Static confidence, contact, burial and geometry checks can support an initial screen. Reproducing Tasks 001–002's simulation-derived numerical references requires their source observables; an alternative screening route receives its own metric definitions and comparison label.

## Execution record

Record source repository/revision, executable or image identity, checkpoint/hash where used, dependencies, license/access, actual commands, hardware, settings and outputs with the [run](runs/README.md). Pin source-era and alternative methods separately. Inspect applicable source/weight licenses before deployment; public source visibility does not grant unrestricted software rights.

A catalog entry or installed package establishes neither platform availability nor successful scientific inference. [STATUS.md](STATUS.md) records current environment coverage.
