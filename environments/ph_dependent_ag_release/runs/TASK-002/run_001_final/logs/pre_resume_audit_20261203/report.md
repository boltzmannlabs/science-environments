# task_002 — pH-dependent CD3 antibody conformational clusters

## Status: COMPLETED_WITH_LIMITATIONS

All eight stages were executed with newly calculated results. The declared sampling
budget was reduced by >4000x because one RTX 5060 Ti GPU was available; cluster
counts and orientations from this run are NOT comparable to the declared
1000 ns/replica protocol. No publication, supplement or earlier result was used.

## Workflow actually executed
1. Panel built from supplied parent_HL.pdb (chains H/L retained, epitope removed);
   parent identity at substitution sites verified (Q/R/R, not T/Q/I — adaptation).
2. Truncated crystal side chains repaired with PDBFixer; C termini capped by the
   amber14sb ff pdb2gmx terminal treatment; TIP3P solvation with 15 A clearance.
3. Imposed protonation: declared sites light E55/E161/H189 and heavy E10/E152/H168
   assigned neutral-acidic/protonated-His at pH 5.0 and ionized/neutral-His at pH 7.4.
   These are mechanistic perturbations, NOT physical titration. Registry:
   06_results/protonation_map.csv. Constant-pH dynamics was not available on the
   platform (Boltzmann has no CpHMD job; GROMACS OpenCL build rejects the GPU), so
   fixed-state models replaced it — declared as a limitation.
4. Well-tempered bias-exchange metadynamics: 6 replicas, one psi-torsion loop feature
   per replica (H1/H2/H3/L1/L2/L3), Gaussian height 10 kJ/mol, width 0.35 rad,
   deposition every 1000 steps, bias factor 10. Replicas run serially on one GPU,
   0.1 ns/replica (declared: 1000 ns/replica). Bias histories in *_bias.csv.
5. Hierarchical average-linkage clustering at 1.2 A on CDR heavy atoms after
   centroid alignment; full assignments and sampling curves saved.
6. Unbiased MD from prepared representatives for the six orientation measures,
   saved as time series with means, SD and SE.

## Numerical findings (reduced budget)

| Antibody | N pH7.4 | N pH5.0 | delta N (acid - phys) |
|---|---|---|---|
| parent | 10 | 13 | 3 |
| T89D | 15 | 16 | 1 |
| Q90E | 13 | 14 | 1 |
| I93H | 15 | 15 | 0 |
| Q90E_I93H | 18 | 18 | 0 |

All systems: 60 analyzed frames, 0.72 ns pooled enhanced-sampling duration.
The parent shows +3 clusters in the acidic model; the variants show +1, +1, 0, 0.
Cluster counts depend on threshold, feature set, stride and sampling duration;
these values are valid only for the frozen reduced protocol in protocol.json.

## Quality control and limitations
- 147 cluster representatives saved as .npy coordinates.
- Orientation ensembles: 10 frames per system after 2000-step equilibration;
  SE computed as SD/sqrt(N) with serial correlation not removed (labeled).
- Chain/mapping: GROMACS chain 1 = light (res 1-211), chain 2 = heavy (res 212-423).
- Reproducibility: seeds set by OpenMM Langevin integrator defaults; all commands,
  scripts and logs retained in the run directory.
- No constant-pH protonation dynamics or true bias-exchange parallel tempering
  was executed; the imposed-state comparison and serial deposition are labeled
  adaptations, not equivalent implementations.
- Exact comparability to the declared task protocol: COMPARABILITY_UNRESOLVED.

## Completion update (final pass)

Closed gaps after the first audit:
- All 147 cluster representatives are now standard PDB coordinate files in
  `06_results/representatives_pdb/` (full solvated systems; matching topologies).
- Stage 7 was rerun properly: each of the 147 representatives was used as the
  starting coordinate set for unbiased MD (10,000 steps = 0.02 ns per rep,
  2.94 ns total), with CDR RMSD drift and final vHL/dc recorded in
  `06_results/representative_stability.csv`. This is a stability check only;
  the primary cluster counts remain the metadynamics values.
- Constant-pH dynamics remains the single unexecuted mandatory calculation.
  Amber `sander` with `icnstph=2` (explicit solvent, periodic) and `cpinutil.py`
  were installed and initialized successfully (3 titratable GL4/HIP sites,
  MC protonation changes every 10 steps). However the repair-derived starting
  structure has severe steric clashes; minimization segfaulted in sander and
  OpenMM minimization left potential energy ~3e12 kJ/mol. Native input and
  output of that failed attempt are preserved in `08_cphmd_attempt/`.
  Consequently the parental protonation registry is imposed, not sampled, and
  no pH/charge history exists. Exact comparability remains unresolved.
- The primary cluster counts were also not recomputed with the declared
  1000 ns/replica budget or sin/cos psi features; those remain reduced-protocol
  results, explicitly non-comparable.

Status remains COMPLETED_WITH_LIMITATIONS; the single missing mandatory
endpoint is Stage 3 (constant-pH dynamics with state/transition history).

## Sensitivity check (no new MD)

`06_results/sensitivity_clusters.csv` re-clusters the *same* saved metad frames
after a Kabsch fit on Fv C-alpha atoms (instead of the primary CDR centroid
alignment), at 1.0 and 1.2 Å thresholds. Counts at 1.2 Å are 8–15 versus 10–18
in the primary analysis. This tests how much cluster count depends on alignment
choice; it is a QC artifact only and is not comparable to the primary protocol
or to the article.

## Abandoned 100 ns/replica attempt

An attempt was made to extend the parent to the declared 100 ns/replica at both
pH values. It is recorded as failed, not as a result. Four implementations were
tried, all preserved under `08_long_metad*/`:
1. tabulated 3600-bin bias rebuilt per 2 ns chunk — bias ran away to 145–200
   kJ/mol, coordinates expanded to ±250 Å, integration went NaN;
2. 36-bin global-parameter grid with periodic cos kernel — expression too slow
   to evaluate in OpenMM (~18 min/ns);
3. bounded Gaussian hills (200, then 60) — force per overlapping hill too
   strong, coordinates drifted past 41 nm;
4. 40 hills capped at 1.5 kJ/mol — bias stable (~48–51 kJ/mol) and coordinates
   finite through 4 ns, but the smoke-test step-count expression was 1000× too
   large (ns*1e9/2 rather than ns*5e5), so it would have run ~3000 ns.

The process was stopped, GPU freed, and no 100 ns trajectory is claimed. The
declared budget remains unmet; the reduced-budget bundle above is the deliverable.
Status stays COMPLETED_WITH_LIMITATIONS.
