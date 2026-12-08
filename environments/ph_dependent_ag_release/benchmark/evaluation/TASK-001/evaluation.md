# Task 01 · W1 anti-TNF-α antibody pH-dependent conformational landscape — evaluation

## Task question

Can the engineered W1 anti-TNF-α antibody's pH-dependent conformational landscape be quantified (CDR backbone RMSD, HCDR3–LCDR3 separation, 2D conformational PMF) at pH 6.0 and 7.4 using constant-pH / GaMD production sampling, so that acidic-condition release is computationally characterized?

[Task definition](../../../tasks/TASK-001-antibody-ph-dependent-conformational-landscape/task.md)

Domain difference from the reference evaluation: the monoclonal-antibody reference tasks optimize *sequence candidates* against predicted interaction scores. This task is a *sampling characterization* task: the sequence is fixed, the deliverable is dynamics-derived observables (PMF surfaces). Sequence design, shortlisting and score-ranking do not apply. Execution and outcome therefore hinge on production sampling, which was not delivered.

## run_001_final

**Record 1**  Original computational run · imported historical execution.
**Chat-to-result support**  Yes · preserved manifests, logs and verification records.

### 1. Hypothesis generation

Could the fixed engineered sequence's pH behaviour be captured by a matched constant-pH/GaMD protocol?

The task supplied the hypothesis: histidine CDR substitutions (Q89H, Y91H, L108H) drive an acidic-condition conformational change that releases antigen. The run's contribution was mechanistic framing — treating the parent as structural control and targeting the CDR RMSD/interloop-distance coordinates as the observables of the release mechanism. It did not generate an independent hypothesis; it operationalized the supplied one. The strategy was sound: matched systems at both pHs, restrained preparation first, then coupled sampling.

### 2. Workflow planning

Comprehensive and frozen early, with two structural weaknesses.

The protocol froze physical parameters, matched solvated systems, the full mandatory budget (4 × 300 ns enhanced + 4 × 200 ns conventional per pH, 20 ns enhanced equilibration), metric definitions, the 0.5-Å/1-Å PMF lattice, reweighting settings and recording cadence before production. Input verification, a repair chain for the starting structure (targeted rotamers → clash rollback → cctbx refinement), and explicit gates for engine validation were planned. Weaknesses: the coupled CpHMD/GaMD engine qualification was planned as a mid-stream activity rather than a pre-flight gate, so sampling never started; and the 0.2-ps all-atom recording cadence was frozen without a storage-budget check, later found to project ~6.3 TB.

### 3. Workflow execution

Deep preparation and diagnostics; zero production sampling.

Executed: input/sequence verification with hash checks, an eleven-branch structural repair chain, matched solvated CpH systems, accepted 4 ns restrained equilibration (1 ns NVT + 1 ns NPT per pH, 20004 phase records, all 42 artifacts hash-verified), and an extensive software-validation campaign (smoke tests, restart determinism tests at two checkpoint families, precision/wrap diagnostics, exact-wrap force controls). All 149 manifest artifacts reconcile. Zero production MD was run: restart qualification failed at the original tolerance (0.0116/0.0115 nm vs 0.002 nm limit), no validated coupled CpH/GaMD implementation existed, and storage was insufficient at the frozen cadence.

### 4. Outcome

No task objective delivered; honest negative record.

None of the three declared objectives (CDR RMSD ensembles, interloop distances, 2D PMF surfaces at production sampling) were produced. The delivered value is a verified preparation baseline and a precisely documented blocker set. The run's own report labels the task INCOMPLETE and states "no PMF or production result is claimed" — an honest record, and the standard the continuation runs inherited.

[Run folder](../../../runs/TASK-001/run_001_final) · [Outcome evidence](../../../results/TASK-001/run_001_final/REPORT.md) · [Config](../../../runs/TASK-001/run_001_final/run_manifest.json)

## run_002_nonmd

**Record 2**  Non-MD analysis run · local continuation, explicitly scoped to no new dynamics.
**Chat-to-result support**  Yes · executed scripts and outputs retained.

### 1. Hypothesis generation

Could static and preparation-data analysis characterize the pH behaviour without dynamics?

This was a genuine, adapted hypothesis: reuse the accepted 4 ns preparation data for descriptive contrasts and test the histidine-switch mechanism with static PROPKA pKa prediction. It is a legitimate fallback hypothesis formed after the user withdrew MD scope — correctly framed as a different question, not a substitute answer.

### 2. Workflow planning

Scoped, frozen, honest about what it could not answer.

Planned: reuse of verified preparation timeseries with block/ACF diagnostics; PROPKA on the retained W1 static structure with disulfide-sentinel exclusion rules declared in advance; explicit labeling of every output as preparation-stage or static-model, never production. It honestly planned around the absent endpoint rather than pretending to reach it.

### 3. Workflow execution

Fully executed for its declared scope.

Ran to completion with zero errors: 20004-frame preparation data re-analyzed (4 condition contrasts), 110 PROPKA groups evaluated at both pHs, of which 102 validated groups (204 rows) survived the pre-declared disulfide exclusion, plus the three introduced-histidine predictions (L89 0.95, L91 3.15, H108 −0.72). All inputs hash-verified against the historical run; frozen comparison bundle produced and verified.

### 4. Outcome

The fallback question answered; the task question untouched.

The preparation contrast (~0.001 Å between pHs) and unfavorable static pKas are real calculated results and were correctly reported as such, including the unfavorable finding that the static model does not support a near-target-pH histidine switch. The task's PMF/population objectives remain undelivered. Later reference comparison against Hong et al. (2021) placed these values honestly against published production CpHMD (~15/~12 Å).

[Run folder](../../../runs/TASK-001/run_002_nonmd) · [Outcome evidence](../../../results/TASK-001/run_002_nonmd/REPORT.md) · [Config](../../../runs/TASK-001/run_002_nonmd/run_manifest.json)

**Table key.** 1 means the stage fully meets the task requirements. 0 means some requirement is unmet or unverified. The score table shows partial credit.


## Classification (0 or 1)

| Record | Run ID | Hypothesis | Planning | Execution | Outcome | Chat support | Record scope |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `run_001_final` | 0 | 0 | 0 | 0 | Yes | Full computational run |
| 2 | `run_002_nonmd` (T1) | 0 | 1 | 1 | 0 | Yes | Non-MD analysis run |
| 3 | `run_003_server` | 0 | 0 | 0 | 0 | Yes | Proxy fixed-charge run |

## Regression scores (0–10)

| Record | Run ID | Hypothesis | Planning | Execution | Outcome | Overall | Rank by scope |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `run_001_final` | 4 | 7 | 4 | 3 | 4.5 | Main 1 |
| 2 | `run_002_nonmd` (T1) | 5 | 7 | 7 | 4 | 5.8 | Main 2 |
| 3 | `run_003_server` | 5 | 6 | 5 | 2 | 4.5 | Progress |
