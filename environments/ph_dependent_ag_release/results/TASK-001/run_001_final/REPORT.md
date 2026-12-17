# Local continuation audit — December 3, 2026

Current task status: INCOMPLETE. Production remains zero; no PMF or production result is claimed.
Recorded UTC: 2026-12-03T11:30:16.490899+00:00

## Verified continuation and completed work

environment import record (docs/decisions/environment_import_record.md) was read first. The original task, protocol, manifests, report and retained logs/validation records were inspected. All 149 historical manifest artifact hashes match after translating the imported split directory layout; all 42 accepted equilibration artifacts independently match their recorded hashes. The accepted 1 ns NVT + 1 ns NPT per pH (4 ns total) was preserved, not rerun. The evidence index read 467 logs and 165 validation/diagnostic JSON records.

The imported CpH engine initially exited 127 because MKL shared libraries were not found. A process-scoped `LD_LIBRARY_PATH` pointing to the already installed conda libraries restores engine startup (exit 0). No package, scientific engine source or binary was replaced. Isolated `python -I` avoids an unrelated PYTHONPATH/ABI conflict; actual analysis versions are recorded.

Copied accepted checkpoints completed a 0.02 ps startup canary at each pH. Two independent checkpoint families then each underwent one-ps uninterrupted-versus-split tests at both pHs using the existing fixed test bias and unchanged numerical tolerances. These are software diagnostics, not adaptive equilibration or production:

Source state | pH | max lambda difference | max coordinate RMS difference (nm) | outcome
2010 ps accepted NPT | 6.0 | 0 | 0 | bounded checks met
2010 ps accepted NPT | 7.4 | 0 | 0 | bounded checks met
2011 ps original failed-test source | 6.0 | 0.0075 | 0.0116308142 | reproduction checks failed
2011 ps original failed-test source | 7.4 | 0.0167 | 0.0114655645 | reproduction checks failed

The original coordinate RMS tolerance is 0.002 nm and lambda tolerance is 0.001. The 2011-ps sources have the exact checkpoint/TPR hashes of the earlier failed tests. Pre-split and seam controls, contiguous 501-row step/bias histories, and source immutability checks were retained. No tolerance was relaxed. A pass from an earlier state does not establish a general restart repair. Chaotic divergence is not by itself proof of an incorrect equilibrium ensemble; this implementation remains unqualified under its existing continuation tests.

A post-MD analysis attempt assumed the wrong native part number and stopped after successful pH-6 native simulations. The failed script and error record were preserved. Analysis was repaired to discover actual native part names, successful calculations were reused, and pH 7.4 then ran. Initial CSV audit path lookups were also corrected for the split layout; all four files matched. No failed attempt was relabeled as production.

## Demonstrated infrastructure limitation and remaining scientific work

The verified preparation XTCs contain 5001 frames each and occupy 1,567,064,396 and 1,567,026,376 bytes. At the existing all-atom 0.2-ps cadence, the required 4000 ns production budget corresponds to 20 million frames and projects to 6.267 TB of XTC alone, before enhanced equilibration, bias/protonation logs and analysis. Available project capacity at the check was 47.21 GB. No suitable additional local persistent filesystem was found. This is an empirical estimate for the existing recording configuration, not an information-theoretic compression lower bound or a claim that no storage-saving alternative could exist.

The additional-storage input dialog timed out without an answer. No source artifacts were deleted and no production cadence, force field, titration method or sampling budget was silently changed. The current configuration is storage-blocked. Separately, original-state restart qualification still fails, adaptive GaMD training/freeze and consistent reweighting remain pending, and all mandatory enhanced/conventional production, PMFs, basin statistics and production uncertainties remain unexecuted. Physical/titration limitations in earlier records remain explicit. This continuation did not resolve every documented blocker.

## Current evidence and restart locations

Native startup, integrity and storage evidence: runs/TASK-001/run_001_final/resume_audit_20261203/
Accepted-NPT checkpoint tests: runs/TASK-001/run_001_final/restart_validation_20261203/
Original failed-test source rechecks: runs/TASK-001/run_001_final/restart_validation_live_20261203/
Detailed continuation record: config/tasks/TASK-001/run_001_final/continuation_20261203.json
New scripts: runs/TASK-001/run_001_final/analysis/local_*.py
Pre-continuation metadata: runs/TASK-001/run_001_final/logs/pre_resume_audit_20261203/

Task definitions, original inputs, accepted trajectories and failed-attempt evidence were preserved. No GitHub edit/push, publication/reference-result lookup, remote scientific submission or background monitor was performed. No simulation is left running by this continuation.

# Historical report below — superseded only where explicitly stated above

# Controlled exact-wrap conditional force test

Recorded UTC: 2026-11-21T13:15:03.252572+00:00

From one double-serialized frozen pH 6.0 conditional state, a copied fixture was translated by integer cell vectors for 442 atoms matching the seam translation pattern. A native 64-bit TRR read-back independently verified the same box, 442 shifts, and maximum lattice-relation residual 1.77635684e-15 nm. This is double roundoff, not mathematically exact real arithmetic. The state originated from float32 seam coordinates and the seam XTC cell; it is not a double native active-CpH checkpoint.

Four zero-step double native reruns used identical frozen protonation coordinates and the same binary input. The maximum force-component difference between translated and reference fixtures was 2.91095148e-10 kJ/mol/nm without bias and 2.91493052e-10 kJ/mol/nm with the fixed test torsional GaMD correction. The test bias was nonzero: 27.0299383 kJ/mol. Native double TRR I/O was used for force comparison. Output coordinate residual was approximately 1.78e-15 nm, so the rerun appears to map the fixtures to almost identical coordinates; this is not an independent test of native force paths that preserve distinct periodic images.

The conditional test supports close representation invariance in this path, but does not establish the cause of the active restart discrepancy, prove correctness of full CpH/GaMD restart, or qualify ensembles or production. Restart gates and previously failed tolerances remain unchanged; no adaptive GaMD, production or PMFs were run.

Evidence: software_validation/cph_gamd_exact_wrap_control/readback_verification.json and verification.json; source fixtures, shifts, native logs and scripts are retained.

# Earlier records (historical)

# Conditional periodic-representation and precision diagnostics

Recorded UTC: 2026-11-21T13:06:40.181677+00:00

Saved pH 6.0 seam states had identical 82 lambda positions/velocities and identical atomic velocities. Of 84,956 atoms, 442 differed by an integer lattice shift. Under the stored XTC box, unshifted atoms had exactly equal positions; shifted atoms retained a maximum minimum-image residual of 7.12806823e-07 nm. This does not identify why forces differed, including at unshifted atoms.

Zero-step native reruns were prepared with the same frozen lambda coordinates, physical topology and copied seam-XTC box, no GaMD overlay and no active CpH dynamics. For the two recorded representations, the single-precision rerun force arrays compared equal through the MDAnalysis reader. The double rerun had a maximum force-component difference of 0.0509310423 kJ/mol/nm and atom-vector RMS 0.000624004734 kJ/mol/nm, independently verified with native double TRR I/O. Native double output coordinates differed by up to 4.77701905e-07 nm. Because the source coordinates already have float32 wrapping residuals and the double input coordinates are not identical, this is not a controlled single-versus-double accuracy convergence test and does not establish the cause of the earlier seam discrepancy. Neighbor-list and coordinate wrapping behavior can also differ. It is not evidence that double precision alone repairs restart consistency.

The initial fixture preparation failed because placeholder atom names did not match topology; original failed files and logs were retained, native atom names restored by order, and both grompp commands then succeeded without warning bypass. No changed physical model or production trajectories. Restart, adaptive training, reweighting, titration and production remain gated.

Evidence: software_validation/cph_gamd_wrap_precision_audit/verification.json, force_precision_comparison.json, native_double_force_comparison.json, fixture files and native logs.

# Earlier records (historical)

# pH 6.0 checkpoint-seam force component diagnostics

Recorded UTC: 2026-11-21T12:53:25.142584+00:00

A separate read-only instrumented CPU engine compared uninterrupted and restarted force buffers at the checkpoint seam; pre-restart controls matched exactly and copied source input hashes were unchanged. Maximum absolute resumed-versus-uninterrupted force-component differences (kJ/mol/nm) were: short-range nonbonded 0.0447998047; listed/bonded including bias and restraints 0.0394153595; long-range direct-virial-buffer increment 0.00615692139; explicit torsional bias correction 0.000126930133. Real-space electrostatics and Lennard-Jones are combined, not separately isolated. Single-precision buffer subtraction introduces rounding, and forces from different buffers can combine or cancel; these maxima are not additive.

The initial diagnostic mistakenly observed only the shift-force buffer and therefore its zero long-range increment was not a PME-force measurement. The corrected test captures the separate virial buffer, retaining the original output. These results localize numerical differences but do not establish whether wrapping/roundoff, force ordering, or another restart detail caused them, nor establish ensemble correctness. The restart gate remains closed and production is zero.

Evidence: software_validation/cph_gamd_restart_force_components_virial_corrected/verification.json and native component traces. Original interim result: software_validation/cph_gamd_restart_force_components/verification.json (long-range interpretation superseded).

# Earlier records (historical)

# Bounded checkpoint seam state diagnostic

Recorded UTC: 2026-11-21T12:34:24.573081+00:00

An isolated engine copy with read-only native tracing ran a pH 6.0 fixed-bias restart comparison. The original engine and prior results were retained. At the seam, uninterrupted and stopping-segment state and forces agreed exactly in this diagnostic. The restarted state had identical atomic velocities and 82 protonation coordinates and velocities. Of 84,956 atoms, 442 were represented in different periodic images; after nearest-lattice correction with the saved float32 box, the all-atom position RMS difference was 2.3148096e-08 nm. Raw-coordinate hashes therefore do not establish physically different positions.

The largest atomic force-component difference at the seam was 0.044692993 kJ/mol/nm. Its cause and physical significance are not established. One and two steps later the trajectories begin to differ; the saved box is from the seam and changes slightly under NPT. These results do not establish statistical restart correctness and do not override the failed longer restart checks at pH 6.0 and 7.4. No production gate was opened.

Evidence: software_validation/cph_gamd_seam_state_trace/verification.json, periodic_comparison.json, seam_threeway.json and raw per-step traces. The analysis initially stopped on an integer-versus-string step-key assertion after the simulations had completed; saved traces were analyzed without rerunning dynamics.

# Earlier records (historical)

# Completed bounded live probes and restart retry

Recorded UTC: 2026-11-21T12:19:02.392737+00:00

Both pH conditions completed prior one-ps active-CpH/fixed-test-GaMD probes with 501 bias records and 82 varying protonation coordinates each. These are short software diagnostics, not validated adaptive GaMD production.

A single-thread deterministic checkpoint comparison then used matching input TPRs, -reprod and -notunepme, with a 0.4-ps split over a 1-ps test. Both pH conditions had identical pre-split exported protonation coordinates and torsional energies, passed the declared seam checks, and retained 501 contiguous native-step bias records. After continuation, trajectory reproduction failed the original tolerances: maximum lambda-coordinate difference was 0.0089 at pH 6.0 and 0.0067 at pH 7.4; minimum-image all-atom coordinate RMS differences reached 0.0113249 and 0.00965124 nm, respectively. These RMS values include solvent. The pH 6.0 source hashes were recorded at analysis, not before the test, and are not evidence of input immutability. pH 7.4 source hashes were checked before and after.

Cause is unresolved. Native GROMACS source notes that end-step logging may alter force code paths; checkpoint restore can also change coordinate representations, so neither observed divergence nor bitwise fingerprints alone prove an incorrect physical restart. The run-specific continuation and estimator remain unqualified under the declared tests. Earlier multithreaded restart failures were retained and were confounded by pre-split divergence. No tolerance was relaxed.

Evidence: software_validation/cph_gamd_restart_deterministic/pH6_analysis_verification.json; software_validation/cph_gamd_restart_retry_pH74/verification.json; software_validation/cph_gamd_live_probe/verification.json. The adaptive-training, reweighting, physical/titration and production gates remain closed. No production trajectory, PMF or uncertainty has been calculated.

# Earlier records (historical)

# Recovered build and exact native force/virial validation

Recorded UTC: 2026-11-21T11:21:45.719843+00:00

The double build failure was isolated to an EDR serialization buffer: the CpH subblock declares float storage while the helper used compute-precision real. A separate source copy now uses an explicitly float serialization buffer. Lambda calculations and checkpoints retain their compute precision. The repaired double engine built, installed, reported its native version and ran compiled/kernel/native diagnostics. Original scientific sources and accepted preparation outputs remain preserved.

The double engine then rejected a custom single-precision CpH checkpoint. This was not treated as corruption of the accepted checkpoint. The original same-precision engine exported physical positions/velocities to standard TRR for conditional diagnostics, with protonation coordinates supplied explicitly and frozen; this is not full CpH restart validation.

The remaining comparison errors were resolved by matching quantities and input precision, not by relaxing thresholds: native pressure differences include a kinetic contribution; the Python TRR path downcast double coordinate/cell data. Native 64-bit TRR fixtures now have a coordinate fingerprint identical to the MD/virial reference. The corrected fixture retains full cell vectors and uses valid second-order one-sided negative-shear stencils with step-halving checks at the cell-reduction boundary.

All 24 Cartesian and six native virial-component comparisons met the previously declared tolerances. Maximum virial residual: 0.0014734737075059456 kJ/mol. These are conditional-force numerical tests on one prepared W1 frame, not production trajectories or validation of all protonation states, equilibrium populations or reweighting Gaussianity. The earlier failed reports remain untouched.

Current evidence:
  tooling/experimental_cph_gamd_double/diagnostic_resolution.json
  software_validation/cph_gamd_exact_trr_gradients_double/verification.json

The next persistent job is proc_997b7ef9f5bd, which builds a separate original-precision engine with read-only true MD step/time instrumentation and an ABI guard. Its queued diagnostics restart COPIES of accepted NPT checkpoints for one ps of active CpH plus a fixed test bias at each pH, retaining physical settings and source files. At this recording it is a build/test pipeline, not a claim that active probes have completed. Live state: tooling/experimental_cph_gamd_live/status.json.

The production gate remains closed. Restart qualification, adaptive GaMD statistics/freeze, reweighting/Gaussianity validation and physical/titration acceptance remain pending. Required production ensembles and PMFs are still uncomputed.

# Earlier experimental development and execution records (historical)

# Experimental CpH/GaMD development record

Recorded UTC: 2026-11-21T10:36:29.715825+00:00

The user explicitly chose local coupling development/validation while retaining the original study and keeping production gated. An experimental, fixed-parameter torsional GaMD module was compiled and exercised against the existing native engine. Original sources, installed binaries and accepted preparation trajectories were not modified.

The candidate adds a harmonic bias of the native IF_DIHEDRAL partition (including improper and CMAP terms), rather than scaling all molecular forces. It requires protonation-independent bonded parameters. Native unboosted energy terms remain identifiable and the boost is recorded separately. The module is test-only, explicitly activated and capped at 10000 force evaluations; it has no adaptive/trained production parameters or qualified restart handling.

Completed evidence:
  The compiled kernel met analytic finite-difference force and exact discrete reweighting identity checks on dimensionless mathematical fixtures. These are not W1 sampling results and do not establish Gaussian cumulant-truncation accuracy.
  Native W1 zero-boost tests reproduced coordinates and forces exactly; a nonzero harmonic boost changed forces as expected.
  All 24 declared Cartesian derivative checks on selected W1 atom coordinates met the original tolerances.

Unresolved evidence:
  The first native stress comparison failed. It mixed constrained MD pressure with unconstrained strain derivatives; positive shear also crossed a reduced-cell boundary.
  A conditional unconstrained check (zero integration steps, test-only 0.5 fs setting to satisfy preprocessing) removed that comparison mismatch but still failed several original stress tolerances. Neither test report was overwritten or relabeled as successful.
  Precision is a hypothesis, not an established cause. An isolated double-precision CPU build/diagnostic sequence is actually running under persistent session proc_eef498be6661. Its live state is tooling/experimental_cph_gamd_double/status.json. It repeats diagnostics and records failures; it cannot open the production gate.

Active-CpH/GaMD dynamics, rigorous restart/frame/bias synchronization, adaptive GaMD statistics/freeze, reweighting/Gaussianity checks and production-model acceptance remain pending. The original production replicas and PMFs remain uncomputed. Prior 4 ns restrained conventional-CpH preparation remains completed and separate.

# Prior execution records (historical)

# Completed restrained constant-pH preparation

Verified UTC: 2026-11-20T23:05:14.213791+00:00

Both pH 6.0 and pH 7.4 completed an additional 1 ns NVT followed by 1 ns NPT, for 4 ns total restrained preparation at a 310 K target. All four native simulation commands exited 0. The post-run audit verified final native log times, all declared phase-specific health screens, finite per-frame observables, unchanged frozen selection hashes and output integrity hashes. No resource-capacity pauses were recorded and no equilibration mdrun remains active.

Last-half mean temperatures (K):
  pH 6.0: NVT 310.03840515690894; NPT 310.0951144827742.
  pH 7.4: NVT 309.9794736567471; NPT 309.9869128574701.

NPT last-half mean pressures were 5.840400282922484 and 4.548902765835907 bar, respectively, versus the 1 bar target. NPT last-half mean densities were 1028.5412420026637 and 1028.397205159157 kg/m3. These passed the declared broad preparation-health criteria; they are not assertions of exact target pressure or rigorous thermodynamic convergence.

Per-frame CDR RMSD and HCDR3-LCDR3 backbone COM separation were calculated for 5001 frames per phase per pH, with each frame's box. The combined CSV contains 20004 phase records, including shared NVT/NPT boundary frames; these are correlated observations, not independent statistical replicates. Descriptive preparation-only coordinate summaries are in the summary CSV; no pH-dependent effect or equilibrium population is inferred.

Verified outputs:
  equilibration/matched_cph_1ns/verification.json
  equilibration/matched_cph_1ns/equilibration_summary.csv
  equilibration/matched_cph_1ns/combined_preparation_coordinate_timeseries.csv
  equilibration/matched_cph_1ns/pH6.0/ and pH7.4/: native trajectories, checkpoints, logs, energies and per-phase diagnostics.

These are restrained conventional-CpH preparation runs, not the required production ensembles. The original coupled constant-pH/GaMD implementation, consistent reweighting, prescribed production replicas, PMFs, sampling support and uncertainty remain uncomputed. No substitute production has been launched. Temperature-dependent titration calibration and residual starting-model acceptance remain scientific limitations, not failures of the completed preparation execution.

# Earlier launch and preparation records (historical)

# Full conventional-CpH equilibration launch record

Recorded UTC: 2026-11-20T17:34:12.284884+00:00

Two native GROMACS processes were verified running: pH 6.0 and pH 7.4, each with eight OpenMP threads at a 310 K target. Each branch requests an additional 1 ns NVT, then diagnostic screening and frozen per-frame metrics, then 1 ns NPT at 1 bar followed by the same checks and metrics. These are restrained PREPARATION trajectories. This launch record is not a claim of stage completion; authoritative current state is equilibration/matched_cph_1ns/status.json and each pH branch's status.json.

The supervisor is a persistent local terminal job, session proc_d8276a1269bc. It saves native checkpoints every five minutes, monitors RAM/CPU/GPU capacity and pauses/resumes on declared thresholds. A native execution failure or failed phase health screen prevents dependent stages; independent pH branches may continue. Source pilot outputs are copied, never appended to in place. The policy and limitations are in equilibration/matched_cph_1ns/policy.json.

A native restart canary exposed the engine's prohibition on changing checkpoint state flags across NVT-to-NPT. The tested preparation handoff therefore preserves physical coordinates/velocities with native grompp -t and explicitly transfers all 82 protonation coordinates at native float32 precision from EDR. Virtual protonation momenta use native seeded reinitialization at the new ensemble boundary: this is NOT full-state checkpoint continuation. The engine and source library were not patched. A small read-only helper uses its native EDR decoder; standard PyEDR rejected this fork's version-6 file. Failed attempts and original files are retained.

The 0.2 ps NPT canary completed native simulation and charge/constraint/lambda checks, but did not meet the long-stage pressure-mean screen. This negative result is retained; no long-stage threshold was relaxed. It tests handoff/software behavior, not pressure equilibration. The analysis execution test is software_validation/cph_restart_canary/analysis_execution_test.json.

The new streaming coordinate implementation uses each frame's triclinic box, including NPT box changes. It was exercised on the real canary and regression-tested on all 51 prior pH-6 pilot frames. Maximum differences from the earlier implementation were 2.4327335579332754e-7 Angstrom for CDR RMSD and 1.1438423452858615e-6 Angstrom for loop COM separation; see software_validation/cph_restart_canary/observable_regression_test.json. Frozen atom selections and mass definitions were unchanged.

Original diagnostic physical/titration choices are retained for preparation; these simulations do not establish titration-calibration accuracy at 310 K or resolve residual static validation flags for production-model acceptance. A validated coupled constant-pH/GaMD implementation and estimator remain unavailable. No coupled production, conventional production replicas, PMFs, population estimates or production uncertainties are queued or claimed complete.

# Prior preparation and stability record (historical)

# Converged minimization and matched short constant-pH pilots

Executed the next preparation/stability stages with the installed CPU GROMACS-constantph engine. Continued minimization reached Fmax 964.54218 kJ/mol/nm, below the declared 1000 criterion. Native logs confirm convergence rather than an iteration-cap exit.

A common 20 ps fixed-protonation NVT warm-up at a 310 K target was followed by a 10 ps active constant-pH pilot at pH 6.0. After review of the declared diagnostics, a matched 10 ps pH 7.4 pilot was run from the same common warm-up state. Physical topology and force-field files were verified byte-identical. Native phbuilder parameter generation changed only the solution pH and the histidine reference-state pKa that must track solution pH. Initial states and lambda seeds were shared for paired setup checks, not independent statistical replicates. No duplicate fixed-protonation warm-up was simulated.

Both active pilots completed 5000 steps at 2 fs, with 51 coordinate frames each at 0.2 ps cadence. Last-half mean temperatures: 309.9741865099602 K at pH 6.0 and 309.8923643426295 K at pH 7.4. Both had finite extracted energies and lambda coordinates, no LINCS warning and no native safety assertion. Recorded lambda ranges: [-0.1260, 1.1049] and [-0.1267, 1.0999], respectively, within the implementation's (-0.15, 1.15) bounds. This is short-run diagnostic evidence, not long-run scientific validation.

Effective charge was reconstructed from native interpolation, actual atom-index groups, buffers, ions and the preprocessed topology. Maximum absolute reconstructed charges were 0.006964 e and 0.006582 e, both below the four-decimal lambda-export rounding bound of 0.009581 e. The unmodified fully protonated topology templates sum to +31 e; the lambda-initialized effective system sums to approximately zero. Raw template charges must not be confused with the active CpH system's effective charges. No charges were normalized or input values modified to force this result.

The frozen observable implementation was exercised on all 102 pilot frames: whole-molecule reconstruction, common H/L periodic image, joint framework alignment, the declared five-loop unweighted backbone RMSD and mass-weighted HCDR3-LCDR3 backbone COM distance. Original selections were not changed. Per-frame values are in software_validation/cph_stability_pilot/pilot_coordinate_timeseries.csv and are explicitly PILOT_DIAGNOSTIC_ONLY. No equilibrated pH contrast or PMF is inferred from them.

Current verification: software_validation/cph_stability_pilot/verification.json.
Pilot summaries: software_validation/cph_stability_pilot/pilot_summary.csv.
Native pH 6.0 trajectory, checkpoint and energy files: software_validation/cph_stability_pilot/pilot6.*.
Native pH 7.4 files: software_validation/cph_stability_pilot/pH7_4/pilot74.*.
Resource monitors recorded no capacity pauses. Previous root reports/manifests were archived under logs/pre_cph_stability_pilot/.

These are restrained conventional-CpH pilots. The mandatory 1 ns NVT, 1 ns NPT, enhanced-sampling equilibration, independent 300 ns GaMD and 200 ns conventional replicas remain unexecuted. Coupled constant-pH/GaMD implementation and consistent reweighting are still unverified. No PMF, basin populations or production uncertainty was calculated; mandatory production endpoints remain null. The original end-to-end study is not complete.

# Earlier open-source installation and W1 runtime check (historical)

Installed the GROMACS-constantph fork (commit 28807b1162cacd9dc797520bc509d12edca13d1a; binary reports 2021-beta1-dev-UNCHECKED) and phbuilder 1.3 (commit 5ef8abde15e783b10f06d29170361c8883a49284) in run-owned directories. This is a CPU-only six-worker GCC13 build, with four OpenMP threads used at runtime. Optional GMXAPI/NBLIB API installation was disabled after unbuilt optional artifacts blocked installation. CLI and actual dynamics were exercised; no full regression-suite or GPU validation is claimed. Scientific engine source was not modified.

Prepared the supplied W1 rollback candidate with the phbuilder-provided modified CHARMM36m/TIP3P model, a dodecahedral solvent box, nominal 0.15 M salt, charge-buffer particles and ASP/GLU/HIS/LYS titration parameters. All fixed substitutions, 430 protein residues and four disulfides were verified against the generated topologies. The final solvated/ionized system contains 84,956 atoms. Charged termini, heavy-atom position restraints and these physical settings are software-test adaptations, not a frozen production protocol.

Executed: 1000-step static minimization (iteration cap reached; Fmax 1843.3165 kJ/mol/nm, no convergence claim), an initial unwarmed CpH attempt that stopped on the lambda-range safety assertion, then one bounded recovery comprising 2 ps fixed-protonation warm-up and 100 steps / 0.2 ps active constant-pH dynamics at pH 6.0, 310 K thermostat target and a 2 fs timestep. The recovery reused the lambda seeds reported by the failed preparation rather than screening seeds. Failed outputs and logs were retained. The range assertion was not disabled.

Verified completed recovery outputs: two coordinate frames (0 and 0.2 ps), 82 time-dependent lambda coordinates with 11 finite samples each, an energy file and restart checkpoint. Recorded lambda range: -0.0362 to 1.0377, within the implementation safety bounds. This is a software runtime check, not an equilibrated antibody ensemble, validated pKa prediction or long-run stability demonstration. The minimum available RAM recorded by the resource guards was approximately 39 GiB, and no capacity pause was triggered.

Primary verification: software_validation/cph_w1_smoke/verification.json.
Trajectory: software_validation/cph_w1_smoke/recovery_cph.xtc.
Protonation-coordinate table: software_validation/cph_w1_smoke/lambda_timeseries.csv.
Activation helper: tooling/activate_cph.sh.

No GaMD, pH 7.4 run, mandatory equilibration, production replicas, reweighted PMF, basin populations or uncertainty estimates were produced. The original coupled constant-pH/GaMD method requirement remains unresolved; conventional CpH runtime success is not a substitute. Production metrics remain null. Previous preparation/capability checkpoints below are historical and are superseded where this section establishes successful local constant-pH execution.

# Earlier continuation: clash rollback validated, production implementation required

The latest request authorizes MD and supersedes the earlier deferral. No MD was launched because a validated coupled constant-pH/GaMD implementation and its consistent reweighting procedure could not be established from the available interfaces. This is a concrete implementation blocker, not a refusal of authorization or a resource-capacity blocker. The clarification requesting implementation documentation/API/executable timed out without an answer.

Executed: compared native all-atom clash pairs, identified nine newly reported pairs, and reverted six previously changed sidechains while preserving the remaining nine rotamer repairs. Original inputs and all preceding candidates were retained. Backbone coordinates are exactly unchanged from the preceding CCTBX-refined model. Local sequence, disulfide, chirality and peptide checks were rerun.

Independent Boltzmann MolProbity job 6b00483a4eb6cc87f0e2287a (MolProbity - 20261120-131639Z - 8e5bd2) completed. Native artifacts contain one measured candidate and zero invalid candidates. New structure: prepared/clash_rollback/W1_clash_rollback.pdb. Counts: 9 rotamer outliers, 2 Ramachandran outliers, 19 clashes (clashscore 2.9448233106013637), 10 CaBLAM outliers, and zero C-beta, bond, angle, cis-nonproline or twisted-peptide outliers. Thus the clash regression is removed without discarding every earlier repair. This is not an automatic structural pass or production-readiness declaration.

Current checkpoint: analysis/end_to_end_resume/checkpoint.json. Native validation and three-branch comparison: <external validation workspace>/molprobity_6b00483a4eb6cc87f0e2287a/. The checkpoint contains exact input identity, QC, implementation-discovery evidence, remaining stages and artifact hashes. Previous top-level manifests/reports were archived under logs/pre_end_to_end_resume/.

Capability discovery: inspected Boltzmann MDS_openMM/MDS_Gromacs request schemas; neither establishes coupled titration/GaMD or synchronized bias/state outputs. ToolUniverse name and description searches found no matching constant-pH/GaMD tool. Two implementation-repository queries returned zero matches. This does not prove that no implementation exists elsewhere. Generic MD or separately available titration/GaMD code is not an equivalent validated coupling. No unrelated simulations, simulated results, literature outcomes or invented calibration values were substituted.

Remaining: documented runnable coupled method and estimator; matched physical-model configuration and solvated systems; all prescribed equilibration/enhanced/conventional sampling; per-frame observables; validated reweighting, PMFs, basin statistics and uncertainty. Dynamic pH-specific metrics remain null and the original end-to-end task is not complete.

# Previous stages (historical)

# Independent targeted-repair validation recovered

The user supplied job ID 6b003d6f8113790ff9a8bdd2. Boltzmann status confirmed terminal Success, and the downloaded native manifest input_path exactly matched the prior uploaded W1_targeted_rotamers.pdb. The local input hash also matched the original upload record. No resubmission was made. The earlier timeout was an ambiguous submission response, not a failed calculation.

Native artifacts contained one measured candidate and zero invalid candidates. Compared with the preceding CCTBX structure, rotamer outliers decreased from 18 to 3, but reported clashes increased from 19 to 28 (new clashscore 4.3397396156230625). Ramachandran outliers remain 2 and CaBLAM outliers remain 10. C-beta, bond, angle, cis-nonproline and twisted-peptide outlier counts are all zero. The new model is not automatically promoted: local heavy-atom packing guards failed to prevent an increase in hydrogen-aware all-atom clashes. No MD or pH-dependent landscapes were calculated.

Native summary: <external validation workspace>/molprobity_6b003d6f8113790ff9a8bdd2/candidate_summary.csv
Native outliers: <external validation workspace>/molprobity_6b003d6f8113790ff9a8bdd2/validation_outliers.csv
Verified reconciliation and before/after measurements: <external validation workspace>/molprobity_6b003d6f8113790ff9a8bdd2/reconciliation.json

The following checkpoint is preserved as historical provenance. Its unknown-submission statements are superseded by the completed, verified job above.

# Targeted sidechain repair checkpoint (historical)

The latest executed non-MD preparation branch is prepared/targeted_rotamers/W1_targeted_rotamers.pdb. It is PROVISIONAL, not promoted for production. Original sources and preceding candidates were preserved. See analysis/residual_review/targeted_checkpoint.json for the timestamp, methods, local QC, submission provenance and hashes.

Local CCTBX rotamer outliers decreased from 18 to 3 using named-library chi rotations with fixed backbone and unchanged heavy-atom packing guards. Remaining rotamer outliers: H18 LEU, L124 GLN and L171 SER. No acceptable alternative was found within the declared two-pass library budget; this is not proof that further repair is impossible.

Both Ramachandran outliers, H63 SER (HCDR2) and H197 THR (constant region), were already outliers in the supplied parent. They were documented, not forced into favored backbone geometry. An inherited outlier is not automatically experimentally correct. Parent-sidechain missingness was tracked: missing atoms were not misclassified as rotamer nonoutliers.

Every backbone atom is unchanged from the preceding CCTBX candidate (maximum shift 0.0 A at saved coordinate precision). Local verification found zero CA chirality-sign flags, zero Ile/Thr CB sign flags, zero nonproline peptide deviations beyond 30 degrees, zero broad bond-length flags and zero nonbonded heavy-atom pairs below 1.2 A. All three fixed edits and four disulfides were preserved. The five task-specified CDR loops and the existing framework alignment masks were not changed. Static RMSD and COM separation are unchanged from the preceding candidate and are not pH results.

Independent validation is unresolved: the new Mol_Probity submission timed out after 120 seconds with no job ID. Experiment: MolProbity - 20261120-123036Z - 137044. The protected local submission record 2367e08091bc483ea680f5dbef15f110 is state unknown with doc_id null. No duplicate was submitted. Its input SHA-256 is recorded in analysis/residual_review/molprobity_submission_unknown.json. Reconcile that exact experiment with the platform before further submission. No native all-atom clashscore, bond-angle validation or CaBLAM report is available for this changed candidate; the preceding candidate's 19 clashes must not be transferred to it.

Residue review: analysis/residual_review/residual_outliers.csv. Local comparison: analysis/residual_review/targeted_repair_comparison.csv. Full local structural QC: analysis/targeted_structural_final/static_qc_and_geometry.json. Previous report and manifests: logs/pre_targeted_rotamers/.

No MD was launched. Matched-solvent preparation, validated coupled constant-pH/GaMD sampling, conventional comparisons and pH-specific landscapes remain unexecuted/deferred. The whole original case study is not complete.

# Previous independently measured CCTBX stage (historical; different candidate)

Updated UTC: 2026-11-20T11:39:55.587906+00:00

Overall original case: INCOMPLETE because MD and pH-dependent landscapes remain deferred by the user. Current non-MD result: TARGETED STRUCTURAL DEFECTS RESOLVED, WITH RESIDUAL QUALITY LIMITATIONS. No dynamics were integrated.

## Verified repairs

The two modeled C-alpha chirality-sign flags and the peptide-geometry blockers were removed by internal-coordinate rebuilding, followed by static relaxation and crystallographic geometry refinement. All three fixed substitutions, paired-chain identities, resolved fragment boundaries and four disulfides were checked. The latest candidate has 430 residues and 3,263 heavy atoms.

The final candidate is prepared/cctbx_refined/W1_geometry.pdb. Local verification is analysis/cctbx_structural_final/static_qc_and_geometry.json. These checks have zero C-alpha chirality flags, zero Ile/Thr C-beta sign flags, zero nonproline peptide deviations beyond 30 degrees, zero gross bond-length flags, and zero nonbonded heavy-atom overlaps below 1.2 A.

## Why the method changed

A direct torsion-restraint minimization temporarily removed the defects, but defects returned when those restraints were released; that attempt was not accepted. PeptideBuilder 1.1.0 + SciPy internal-coordinate closure then constructed L stereochemistry and closed the segments against existing anchors. An observed cis-proline at H156-H157 was preserved; forcing it trans made closure fail. The source L107-L108 cis-like non-proline junction was replaced by a modeled trans alternative. This is an explicit preparation adaptation, not an experimentally established correction. The original coordinates remain unchanged in inputs/.

Missing-loop and adapted-segment construction records: prepared/internal_coordinate_repair_v3/construction_log.json. Temporary fixed-state vacuum relaxation: prepared/internal_relaxed_v3/static_repair_log.json. CCTBX settings: analysis/cctbx_refinement.phil; native log: logs/cctbx_geometry_refinement.log. CCTBX completed its three minimization macrocycles and emitted a PDB, then its optional mmCIF/statistics export failed because standalone Probe was not registered with libtbx. The emitted PDB was not assumed valid: it was independently measured by a second successful Boltzmann MolProbity job.

## Independent MolProbity measurements

Both jobs completed and their downloaded native artifacts were inspected. Engine: CCTBX MolProbity command-line validators, cctbx-base 2025.11 / chem_data 2025.11. Measurement-only mode was used; no quality thresholds were invented and neither platform Success nor measured status means an automatic structural pass.

Metric | Before crystallographic refinement | After
--- | --- | ---
clashscore | 1.5499070055796653 | 2.9448233106013637
num_clashes | 10 | 19
ramachandran_outliers | 13 | 2
ramachandran_favored_percent | 92.72300469483568 | 96.0093896713615
rotamer_outliers | 17 | 18
cbeta_outliers | 3 | 0
cis_nonproline | 0 | 0
twisted_peptides | 0 | 0
bond_outliers | 0 | 0
angle_outliers | 38 | 0
cablam_outliers | 15 | 10

The targeted bond/angle, C-beta and peptide defects are zero in the independent final report. Ramachandran outliers decreased from 13 to 2. Rotamer outliers increased from 17 to 18 and clashes from 10 to 19, so not every quality dimension improved. Residual outliers remain explicit; no all-clear or production-ready claim is made. Reducing every prior-derived outlier to zero is not proof of experimental correctness.

Native before-QC job: Mol_Probity, 6b002a944eb6cc87f0e21f57.
Native after-QC job: Mol_Probity, 6b00303b4eb6cc87f0e22045.
Comparison: <external validation workspace>/molprobity_repair_comparison.csv
Final native report: <external validation workspace>/molprobity_6b00303b4eb6cc87f0e22045/candidate_summary.csv
Final native outliers: <external validation workspace>/molprobity_6b00303b4eb6cc87f0e22045/validation_outliers.csv

## Static geometry, not a pH effect

Latest candidate CDR backbone RMSD to parent under the frozen joint framework fit: 0.340498 A. HCDR3-LCDR3 backbone COM distance: 11.471934 A. These changes reflect preparation/refinement, not sampled pH dependence. No pH-specific conformational PMF, basin population, trajectory statistic or uncertainty was calculated.

## Remaining before any future MD

Residual Ramachandran/side-chain/CaBLAM flags require review against source uncertainty, especially within CDRs; the full native outlier list is retained. Constant-pH/GaMD implementation, titration calibration, matched solvation, complete physical protocol and runtime validation remain unresolved or deferred. The old numbering upload was not repeated; local numbering is complete.

Reference-data manifests and licenses are under tooling/. Original inputs were not modified. No expected case outcomes or research papers were consulted. An intermediate relaxation output path was superseded during v3 execution; that limitation and the preserved/corrected locations are recorded in analysis/structural_repair_status.json.

Earlier status reports are archived in logs/pre_stereochemical_repair/.
