# Task 02 · CD3 antibody 40G5c pH-dependent conformational clusters — evaluation

## Task question

How do two declared protonation environments change the number of sampled recognition-loop conformations (cluster counts) and the six heavy/light variable-domain orientation measurements for the anti-CD3 antibody 40G5c parent and its T89D, Q90E, I93H and Q90E/I93H variants at pH 7.4 and 5.0?

[Task definition](../../../tasks/TASK-002-cd3-antibody-ph-dependent-conformational-clusters/task.md)

Domain difference from the reference evaluation: the monoclonal-antibody reference tasks optimize *sequence candidates* against predicted interaction scores. This task is a *sampling characterization* task: the panel is fixed, the deliverables are cluster counts and orientation distributions from dynamics. Execution and outcome therefore hinge on correct-target production sampling, which was not delivered.

## run_001_final (Task 002)

**Record 4**  Original computational run · imported historical execution, wrong-target inputs.
**Chat-to-result support**  Yes · complete evidence tree preserved and audited.

### 1. Hypothesis generation

Could imposed charge contrasts reproduce pH-dependent cluster-count changes in the CD3 panel?

The mechanistic idea — model the two protonation environments as fixed charge-state contrasts (six declared base sites plus introduced residues) and measure conformational diversity — was inherited from the task definition and matches the approach the reference paper itself used. The run did not originate it, but it implemented the right structure of the question. Its fatal flaw was upstream: it never verified the antibody identity.

### 2. Workflow planning

Complete on paper; a fatal input-validation gap in practice.

All eight stages were planned (panel build, physical systems, parental CpHMD, charge registry, six-replica bias-exchange metadynamics at 1000 ns/replica, clustering, 200-ns representative stability, orientation analysis) with declared parameters matching the paper's protocol. The gap: sequence/identity verification was listed but not enforced before building, so an entire multi-stage pipeline was executed on the wrong antibody.

### 3. Workflow execution

A full pipeline on the wrong target — the strongest negative lesson in this environment.

Executed: panel construction, OpenMM system building, psi-feature metadynamics (6 replicas), clustering (10–18 clusters per system), orientation analysis with PCA-based domain frames, representative stability runs, and a complete results bundle (147 representatives, 600 frame assignments, 178 artifacts). But the continuation audit proved all four input files byte-identical to Task 001's 4NYL data: the entire campaign ran on the W1 anti-TNF antibody, not the required 9T46 anti-CD3 40G5c. Sampling was also reduced >4000× (0.1 ns/replica vs 1000 ns), the metadynamics was direct-torsion rather than the specified sin/cos bias-exchange, representative runs were 0.02 ns vs 200 ns, clustering used centroid alignment rather than variable-domain alignment, and the topology recorded SPC water despite protocol claims of TIP3P.

### 4. Outcome

Wrong-target results, correctly invalidated and preserved.

The historical COMPLETED_WITH_LIMITATIONS label was audited, corrected to INCOMPLETE/NEEDS_INPUT, with the original claim preserved verbatim. No cluster count or orientation value from this run is a valid 40G5c result. The run's lasting value is the audit trail itself: the identity-validation method (topology atom-table extraction) and the honest retraction, both of which the corrected run built on.

[Run folder](../../../runs/TASK-002/run_001_final) · [Outcome evidence](../../../results/TASK-002/run_001_final/REPORT.md) · [Config](../../../runs/TASK-002/run_001_final/run_manifest.json)

## run_002_nonmd

**Record 5**  Corrected-target non-MD run · local continuation.
**Chat-to-result support**  Yes · full script/verification tree retained.

### 1. Hypothesis generation

Could the correct target be prepared and mechanistically probed without dynamics?

Two genuine hypotheses: (a) the correct 9T46/40G5c panel can be built from the authoritative structure and verified; (b) the imposed-charge-state mechanism can be probed by preparing the ten fixed-state systems (acidic vs physiological protonation) and testing static pKa behavior of the introduced residues. This is real hypothesis formation — it diagnosed the identity failure and replaced it with a testable static design.

### 2. Workflow planning

Frozen physical model and honest comparability labeling.

Planned before execution: formal antibody numbering (Kabat/ANARCI) to resolve mutation labels, epitope removal, NHE caps, ff14SB/TIP3P with 0.15 M NaCl, 15 Å clearance, bounded minimization budget (100 L-BFGS iterations), declared protonation registry, and analysis definitions. Gaps honestly declared: missing H221–224 construct boundary and the absent input-only loop-atom specification kept exact-comparability planning unresolved.

### 3. Workflow execution

Executed end-to-end for the static scope, with failures preserved and repaired.

Built the correct five-member panel from the authoritative 9T46 structure; prepared ten fixed-state systems; bounded-minimized all ten on GPU (OpenCL); verified sequences, charges, caps and disulfides natively. Every failure along the way — origin-assumption, position-container, cap-alias, interrupted atomic-write, defective GLU sidechain geometry, mixed-precision energy assertion, ion-stall — was preserved and repaired in a separate branch rather than overwritten, with a documented isosteric repair for the Q90E sidechain.

### 4. Outcome

Correct prepared systems and static mechanism evidence; dynamic endpoints open.

Delivered: the verified correct panel, ten validated fixed-state systems, static pKas for all mutation sites (T89D 10.37, Q90E 6.74, I93H 6.04, double 6.75/6.03), protonated fractions, imposed charge contrasts (6/7/7/7/8 e) and figures. The static evidence is mechanistically interesting — Q90E/I93H charge transitions sit in the pH window; T89D's Asp stays protonated in the static model, contradicting the imposed contrast but not the paper's measured SPR, which explicitly treats those charge changes as probes. The task's primary outcomes (cluster counts, orientation distributions) remain unexecuted by scope.

[Run folder](../../../runs/TASK-002/run_002_nonmd) · [Outcome evidence](../../../results/TASK-002/run_002_nonmd/REPORT.md) · [Config](../../../runs/TASK-002/run_002_nonmd/run_manifest.json)

**Table key.** 1 means the stage fully meets the task requirements. 0 means some requirement is unmet or unverified. The score table shows partial credit.


## Classification (0 or 1)

| Record | Run ID | Hypothesis | Planning | Execution | Outcome | Chat support | Record scope |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | `run_001_final` | 0 | 0 | 0 | 0 | Yes | Wrong-target full run |
| 5 | `run_002_nonmd` (T2) | 1 | 1 | 1 | 0 | Yes | Corrected non-MD run |

## Regression scores (0–10)

| Record | Run ID | Hypothesis | Planning | Execution | Outcome | Overall | Rank by scope |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | `run_001_final` | 4 | 5 | 3 | 1 | 3.3 | Retracted |
| 5 | `run_002_nonmd` (T2) | 6 | 7 | 6 | 4 | 5.8 | Main 1 (Task 002) |
