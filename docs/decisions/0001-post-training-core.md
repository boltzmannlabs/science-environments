# ADR 0001: Shared scientific contracts and independent evaluation

- Date: 2026-12-04
- Status: Proposed in this change
- Scope: additive post-training core; existing environment evidence is preserved

## Context

The repository defines useful task/configuration/run/result conventions, but its
domain implementations use different runtimes and grading interfaces. Training
requires executable rewards whose interpretation, provenance and failure modes
remain stable across episodes. Recursive improvement additionally requires an
evaluation process the candidate cannot change to improve its own score.

## Decision

Add a small `src/science_envs` package with no runtime dependencies. Put shared
contracts and partition checks there, and keep domain workflows under their
existing `environments/` paths. This intentionally extends the root layout:
infrastructure shared by every environment should not belong to one domain.
Add root tests and a narrowly scoped CI workflow.

Use a public analytical fixture to test the infrastructure. Mark it synthetic,
identify its analytical policy, and make all task and verifier versions explicit.
Keep archived results under their existing evidence labels.

Separate successful execution, scientific acceptance, reward, and evaluator error.
Keep missing components in a fixed reward denominator and support required gates.
Require an operator-controlled full split catalog and replay verification before
SFT export. Hashes provide content identity, not authenticated evidence.

Integrate established execution/training frameworks through version-pinned adapters
after a domain task passes verifier qualification. Keep the task contract independent
of the first adapter. Container isolation, token-level rollout capture, trainer
integration, and candidate promotion are later work, described in the roadmap.

## Consequences

The initial core executes on a CPU without a model service or scientific software
installation. Existing domain tasks need explicit adapters and validation. The
calibration example exercises the contract; it does not establish scientific
generalization or training benefit.

Evaluation assets, catalogs, scorer revisions, budgets, and admission policies must
be administered independently of a self-modifying candidate. Proposed evaluator
improvements follow separate scientific review and qualification before use in
future comparisons.

## Acceptance evidence

The PR records actual local tests and package/CLI checks. Review and CI status
remain separate from those local results. No scientific evaluation or model
post-training result is asserted by this architecture decision.
