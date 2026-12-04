# Post-training and recursive improvement roadmap

**Planning date:** 4 December 2026. **Audited baseline:**
[`b660436ffc916e2e8d3f89d879c597074834fc7d`](https://github.com/boltzmannlabs/science-environments/tree/b660436ffc916e2e8d3f89d879c597074834fc7d).

Science-Environments should become a dependable scientific task and verification
layer that demonstrates improvements in trained models and agents. Its strongest
potential contribution is a collection of scientifically defensible tasks,
reusable verifiers, reproducible execution, and credible evidence of transfer.
Environment counts alone do not establish that quality.

This document proposes an initial six-to-eight-week engineering programme. Its
schedule is conditional on staffing, accessible datasets, functioning local
compute, and the findings of the first verifier audits. It reports no model
training, independent replication, scientific evaluation, or experimental results.

## Starting point and scope of this change

The baseline contains 13 environment directories and an existing scientific
evidence archive. It has domain-specific implementations and graders, but no
shared root runtime or root CI workflow. Preserve historical task IDs, run
records, result files, and evidence labels. Migrations should add explicit
cross-references and reviewed mappings, following
[CONTRIBUTING.md](../../CONTRIBUTING.md), rather than silently rewriting history.

The companion v0.1 foundation introduces standard-library task/result contracts,
fixed-weight reward aggregation, declared source/content split auditing, a public
synthetic calibration fixture, episode records, reverified train-only SFT export
against an operator-controlled split catalogue, a CLI, and CI checks. These are
software foundations. Contract validation checks structure, not scientific truth;
hashes detect changes, not authorship; declared split checks cannot discover
unknown related samples or omitted holdouts.

**Framework adapters, actual training, a recursive improvement controller,
isolated grading, and an unseen scientific benchmark remain roadmap work.** The
calibration fixture is public synthetic test material. It must not become evidence
of hidden-benchmark performance or an on-policy RL replay buffer. Existing domain
environments do not automatically inherit the new contract.

## Target architecture

Keep the scientific core independent of any one training framework. It should
own task identity, scientific acceptance, provenance, split policy, and evidence.
Adapters should translate that contract into established execution and training
systems. Harbor already packages instructions, environments, solutions, and
verifiers; OpenEnv provides stateful interaction and local Docker execution;
TRL documents environment-based training; verl supports asynchronous agent
rollouts.[1][2][3][4]

| Layer | Responsibility | First implementation objective |
|---|---|---|
| Task registry | Versioned instances, sources, capabilities, splits | Register audited analytical tasks |
| Execution | Local tools, isolated workspace, budgets, reset | Reproduce a task from a clean environment |
| Verification | Scientific checks, acceptance, reward, evidence | Score reference and adversarial submissions |
| Episode store | Inputs, actions, outputs, costs, lineage | Replay and diagnose one complete episode |
| Training adapters | Valid exports and online interactions | Complete one local training recipe |
| Evaluation and promotion | Matched comparisons, retention, confirmation | Produce an auditable candidate decision |

Use local model hosting by default. Record actual model revisions, tokenizer
versions, hardware, serving settings, and measured throughput when available;
do not size the project around an unverified model name or assumed performance.
Start with one supported trainer and one execution adapter. Pin dependencies and
test their interfaces: current main-branch documentation is not a promise of
compatibility with an arbitrary installed release.

## Expand the task contract deliberately

Retain `task.md` as the readable statement of the scientific objective. Associate
it with a versioned machine-readable manifest. The v0.1 identity fields are a
starting point; add the following in a documented schema revision before using
the broader runtime:

| Contract area | Required information |
|---|---|
| Identity and lineage | Task, instance, family, generator, seed, code revision, input hashes |
| Scientific meaning | Capabilities assessed, assumptions, exclusions, evidence type |
| Inputs and sources | Dataset release, accession or source identity, licence, attribution, permitted redistribution |
| Outputs | Artifact paths, formats, columns, units, missing-value policy, schema version |
| Acceptance | Verifier identity, references, tolerances, invariances, required constraints |
| Execution | Image digest, dependency lock, tool versions, reset policy, network access |
| Budgets | Model tokens, calls, elapsed time, memory, tool/simulation cost limits |
| Partitioning | Split, global source group, task family, transformation lineage |

Budget fields must distinguish generated tokens from tool-output tokens and
per-attempt limits from total episode limits. Dataset licensing is independent
of the repository's software licence. A licence string is metadata; it does not
establish that redistribution or training rights have been checked.

For scientific equivalence, declare what can vary without changing correctness:
row ordering, equivalent identifiers, valid unit conversions, floating-point
tolerances, or mathematically equivalent outputs. Do not require one reference
workflow when several methods satisfy the stated scientific contract. Claims
supported only by simulations must retain that evidence category.

## Treat verifier reliability as a release requirement

Every migrated verifier needs an acceptance corpus with independently justified
valid submissions, invalid submissions, and difficult boundary cases. Include
missing fields, non-finite values, wrong units, duplicate identifiers, mismatched
sample labels, partial artifacts, and plausible but incorrect answers.

Add metamorphic tests: transformations that should preserve the answer and
transformations that should change it. For example, reordering rows should not
change an order-independent analytical result; swapping sample labels should
affect a label-dependent comparison. These tests supplement scientific review;
they do not prove a reference answer is correct.

Add adversarial submissions that attempt to obtain credit through empty outputs,
copied examples, malformed types, selective omission, or exploitation of grading
thresholds. Test valid alternative representations to measure false rejection.
Where feasible, compare two independently implemented calculations or a trusted
published reference. A model-generated answer checked only by the same model is
insufficient evidence of ground truth. Research on noisy RLVR annotations
reinforces the need to audit reference correctness before scaling generation.[7]

Keep acceptance, reward, and infrastructure status separate. A verifier crash or
unavailable reference is an evaluation error requiring investigation, not a
training zero. A genuinely invalid submission receives its specified failure
outcome. Fixed-weight partial credit should reflect verified scientific subgoals;
missing checks must not inflate the score through denominator changes.

Before accepting untrusted agent execution, place the grader and protected
reference data outside the candidate's writable runtime. Transfer only declared
artifacts into a clean grader environment. Harbor documents a separate verifier
environment pattern, but adopting and testing that boundary is future work here.[1]

## Build training data from attributable episodes

Generalise episode records to include observations, messages, tool calls/results,
artifact hashes, policy identity, resolved configuration, verifier evidence,
termination reason, and measured resource use. Preserve failed attempts for
diagnosis even when they are ineligible for a particular training export.

SFT should begin with reverified successful training episodes. Preference pairs
must share the relevant task and budget and have defensible outcome differences;
avoid labelling a merely longer or more confident answer as better. Export
selection rules, source balance, deduplication, and exclusions must be recorded.

Online RL needs additional trainer-specific information, including the actual
generated token IDs, masks, sampling parameters, rollout policy revision, and
probabilities required by the algorithm. Text transcripts cannot reconstruct
these reliably: verl documents why detokenisation and retokenisation can change
tokens and affect advantage computation.[4] The current fixture export supports
SFT messages only. Start online RL after the task distribution produces useful
reward variation and a local end-to-end training integration is verified.[3]

Use generated tasks to extend coverage only after they pass the same admission
process. Keep derivations, source lineage, and generation settings. Paraphrases
and new random seeds are not automatically new scientific families.

## Partition for scientific generalisation

Maintain separate training, development, confirmation/test, and audit collections
with explicit access rules. Training exports must consult a complete trusted
catalogue controlled by the operator. Candidates must not choose their own split
labels or remove conflicting records from that catalogue.

Group related instances before splitting. Depending on the task, the appropriate
group may be a source study, dataset accession, chemical scaffold, related
sequence cluster, analytical template, or workflow family. Record the grouping
algorithm and its parameters. Exact hash/source checks should be supplemented
with near-duplicate detection, domain-specific similarity checks, and review of
transformation lineage.

Public tasks measure reproducibility and known-task competence. Newly curated,
withheld families assess transfer. Keep source-level separation across different
environment directories, and document known possible pretraining exposure.
Contamination screening cannot prove absence of exposure; report its methods and
limits. Matched budgets, contamination checks, variance, and calibration are
necessary to interpret claimed post-training gains.[8]

## Three improvement loops with a protected evaluation boundary

**Weight improvement:** collect episodes, curate them, train a checkpoint, and
compare it with its parent. Hold the agent harness fixed when measuring the
effect of changed weights.

**Agent improvement:** propose changes to code, tool selection, prompts, memory,
or orchestration. Hold model weights fixed when measuring a harness change.
Store candidate-parent lineage and retain useful alternatives in an archive.
Darwin Gödel Machine is a research precedent for archive-based empirical agent
modification, not evidence that scientific tasks here already improve.[5]

**Meta-improvement:** experiment with the process that diagnoses failures,
generates candidates, selects curricula, and chooses future experiments.
Hyperagents explicitly studies editable task and meta-agent behaviour.[6] A
claim of recursive improvement here requires evidence that the updated process
produces better subsequent improvements under a matched search budget.

All three loops must submit candidates to an operator-controlled evaluation and
promotion process. Candidate changes cannot modify protected references, scoring
rules, heldout assignments, or acceptance thresholds. Verifier changes require
their own reviewed version and rebaselining. Evaluate combined weight-and-harness
changes separately after the individual effects are understood.

Predeclare the primary metric, minimum useful improvement, regression bounds,
sample size or stopping procedure, and budget. Evaluate parent and candidate on
the same instances with matched inference, tool, and search budgets. Include
per-family results, repeated trials where stochastic, capability retention,
calibration or abstention when applicable, and cost.

Development feedback may guide repeated proposals. Confirmation data must remain
separate, with consultation counts and decisions logged. Repeatedly selecting
candidates against the same holdout turns it into development data. Use limited
confirmation rounds with fresh withheld batches or a justified sequential
testing protocol that accounts for adaptive testing. A single confidence
interval does not solve unlimited repeated selection. Archive rejected candidates
and retain a tested rollback path.

## Proposed execution sequence and outcome gates

The first migration should use existing `Proteomics_analysis` analytical graders.
They offer a concrete path to structured artifacts and checkable analytical
outputs. Next repair and audit `Omics_analysis` graders before connecting them to
training. Extend into numeric calculation, units, scientific data handling, and
cheminformatics analysis after those contracts work. This sequence prioritises
verifiable computational work; it does not require biological engineering or
laboratory execution.

| Proposed period | Work and accountable role | Exit evidence |
|---|---|---|
| Week 1 | Platform owner and domain reviewer inventory tasks and reproduce the foundation | Task registry, data rights notes, baseline commands, documented blockers |
| Week 2 | Proteomics owner ports selected analytical graders | Reference, alternative-valid, invalid, metamorphic, and adversarial cases scored correctly |
| Week 3 | Omics owner repairs graders; platform owner adds isolated execution | Reproduced defects and fixes, clean reset, protected grader, explicit error handling |
| Week 4 | Data owner creates source-grouped partitions and broader numerical/data tasks | Audited split catalogue, licences, difficulty pilot, withheld-family protocol |
| Weeks 5–6 | Training owner integrates one local trainer | Reproducible SFT baseline, followed by an RL pilot only if readiness gates pass |
| Weeks 7–8 | Evaluation owner runs controlled agent-improvement experiments | Matched-budget comparison, confirmation decision, retention report, rollback demonstration |

Assign one responsible owner per deliverable, with a separate reviewer for
scientific acceptance and promotion decisions. Review findings can delay later
stages. Do not compensate for a failing verifier by increasing dataset size or
adding more training frameworks. Meta-improvement should remain an experiment
until the first two loops produce interpretable evidence.

## Quality dashboard and release decision

Publish denominators and uncertainty alongside headline scores. Initial proposed
engineering gates are zero false accepts on the curated known-invalid acceptance
corpus, all reference and approved alternative solutions accepted, no declared
cross-split collisions, and reproducible fixture results in a clean supported
runtime. Passing these finite tests does not establish zero population error.

| KPI | Measurement and interpretation |
|---|---|
| Verifier quality | False accept/reject counts by failure type; corpus size and review provenance |
| Reproducibility | Agreement across clean reruns; stochastic variance and environment errors |
| Difficulty | Success distribution and within-group reward variation by task family |
| Generalisation | Heldout-family improvement at matched budgets, with uncertainty |
| Efficiency | Success versus tokens, tool cost, runtime, and measured training compute |
| Retention | Prespecified unrelated capability and reliability regression checks |
| Improvement process | Candidate success rate and confirmed gain per search budget |

Keep training reward, public benchmark performance, and withheld confirmation
results separate in reports. Release a reproducible recipe and its failures as
well as successes. A credible initial milestone is an audited task collection
that produces repeatable heldout gains, with clear limitations. No result in this
change establishes that milestone or a ranking against other environments.

## Primary sources

Sources were checked on 4 December 2026. Upstream documentation is mutable;
implementation work must pin and verify the chosen release.

1. **Harbor, official task-creation documentation.**
   https://github.com/harbor-framework/harbor/blob/main/skills/create-task/SKILL.md
   — Task packaging and separate verifier environments.
2. **OpenEnv, official overview.**
   https://huggingface.co/docs/openenv/index
   — Stateful APIs, isolated environments, and local Docker deployment.
3. **Hugging Face TRL, OpenEnv integration.**
   https://huggingface.co/docs/trl/main/openenv
   — Environment-based multi-turn training, reward discrimination, and outcome checks.
4. **verl, Agentic RL Training.**
   https://verl.readthedocs.io/en/latest/start/agentic_rl.html
   — Asynchronous rollouts and preservation of original generated tokens.
5. **Zhang et al., Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents.**
   https://arxiv.org/abs/2505.22954
   — Revised 12 March 2026; empirical agent modification and candidate archives.
6. **Zhang et al., Hyperagents.**
   https://arxiv.org/abs/2603.19461
   — Revised 1 November 2026; editable task and meta-agent improvement procedures.
7. **Zhu and Kang, Noisy Data is Destructive to Reinforcement Learning with Verifiable Rewards.**
   https://arxiv.org/abs/2603.16140
   — Revised 29 July 2026; experimental evidence for the importance of correct reward annotations.
8. **Wu et al., Position: The Hidden Costs and Measurement Gaps of Reinforcement Learning with Verifiable Rewards.**
   https://arxiv.org/abs/2509.21882
   — Revised 25 May 2026; budget controls, contamination, calibration, and measurement limits.
