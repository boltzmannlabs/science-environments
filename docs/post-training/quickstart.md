# Post-training core: quick start

Version: **0.1.0**. This is an executable infrastructure foundation, with a public
synthetic linear-calibration fixture. It is not an unseen scientific benchmark,
a model training result, a container sandbox, or a completed recursive improvement
system. Existing domain environments have not been migrated by this change.

## Install and run locally

Python 3.10 or newer is required. The package has no runtime dependencies. Run from
the repository root in a Python environment of your choice:

```bash
python -m pip install --no-deps .
science-envs demo --seed 42 --reference
python -m unittest discover -s tests -v
```

The demo fits an ordinary least-squares line to seven synthetic observations. The
reference solver computes the answer analytically. The emitted episode identifies
its producer as `reference`; it is not an LLM-generated trajectory. There is no
model API call, GPU requirement, arbitrary code execution, or external service.

For source-only use without installing:

```bash
PYTHONPATH=src python -m science_envs demo --seed 42 --reference
PYTHONPATH=src python -m unittest discover -s tests -v
```

## Generate an auditable record and SFT example

Use a fresh directory. The CLI refuses to overwrite an existing destination.
This example includes a train and a development manifest in its catalog. Both
are public fixtures; their split labels do not make them independent scientific
holdouts.

```bash
mkdir -p /tmp/science-envs-example
science-envs demo --seed 42 --split train --reference \
  --output /tmp/science-envs-example/run.json
python - <<'PY'
import json
from pathlib import Path
from science_envs.calibration import make_task

root = Path('/tmp/science-envs-example')
train = json.loads((root / 'run.json').read_text())['manifest']
dev, _ = make_task(43, 'dev')
with (root / 'catalog.json').open('x') as stream:
    json.dump([train, dev.to_dict()], stream, indent=2)
PY
science-envs audit-splits /tmp/science-envs-example/catalog.json
science-envs export-sft /tmp/science-envs-example/run.json \
  --catalog /tmp/science-envs-example/catalog.json \
  --output /tmp/science-envs-example/sft.jsonl
```

The exported row contains `messages` and provenance metadata. An actual trainer
must select the message columns, apply its model's chat template, and record its
own tokenizer, model, configuration, and training-data identity. No trainer is
invoked here. This export is for supervised fine-tuning (SFT); it does not contain
generated token IDs, masks, policy probabilities, or other trainer-specific
information required for online policy optimization.

For an external answer, put exactly `slope` and `intercept` in a JSON object and
identify the actual producing policy:

```bash
science-envs demo --seed 42 --submission answer.json \
  --policy-id actual-model-or-agent-revision --output run.json
```

The policy identity is supplied by the operator, not authenticated by this CLI.
A wrong but well-formed answer produces a completed verification with reward zero.
A malformed answer produces `invalid_submission`; an invalid evaluator input
produces `error`, which has no numeric reward. A successful CLI exit means the
record was produced; inspect `verification.success` for task success.

## Implemented contracts

| API | What it guarantees | What it does not establish |
|---|---|---|
| `TaskManifest` | Explicit task/instance/family/source identity, versions, split, input digest, license and evidence label; strict fields | Scientific validity, legal clearance, runtime isolation, appropriate semantic grouping |
| `VerificationResult` | Bounded finite reward, finite metrics, explicit acceptance, invalid-output/error distinction | That a domain metric is a correct or complete scientific objective |
| `rewards.aggregate` | Fixed denominator, missing components score zero, required success gates, evaluator errors invalidate reward | Appropriate scientific weights or protection if the candidate controls the evaluator |
| `audit_partitions` | Detects duplicate instance identity and declared cross-split input/source-group overlap | Near-duplicate detection, pretraining contamination, unknown study relationships |
| `CalibrationEnv` | `reset` and one terminal `step`; deterministic public inputs; numeric verification | Gymnasium/OpenEnv compatibility, tools, isolation, long-horizon episodes |
| `export_sft` | Reconstructs the fixture, checks identities and hashes, reruns verification, exports only successful train records in the supplied catalog | Catalog authenticity, omitted holdouts, signed attestation, online RL compatibility |

`source_group_id` has global scope. Use a namespaced identifier, such as a dataset
release plus source-study identity. Related records in different environments
must retain a shared group when that relationship creates leakage. The fixture's
seed grouping only demonstrates duplicate-instance controls: new seeds in the
same formula family do not demonstrate generalization to new families.

The version-one JSON hash uses sorted keys and compact UTF-8 serialization. It
rejects non-JSON objects and non-finite floats. It preserves numeric representation:
`1` and `1.0` have different hashes. It is not RFC 8785 canonicalization or a
semantic-equivalence detector.

## Python environment interface

```python
from science_envs.calibration import CalibrationEnv, reference_solution

env = CalibrationEnv()
observation = env.reset(seed=42, split='train')
manifest = env.manifest
result = env.step(reference_solution(observation))
assert result.success
```

The reference solver is deliberately available for testing. A second step after
termination raises an error until `reset` is called. Returned observations are
copies; mutating one does not mutate the verifier's reference. This protects an
in-process API invariant, not a security boundary against arbitrary Python code.

## Reward policy

Declare the full rubric before submission. Its denominator must not change
according to which output files the agent chooses to supply. For example:

```python
from science_envs import VerificationResult
from science_envs.rewards import aggregate

good = VerificationResult('completed', 1.0, True, {}, ())
result = aggregate({'validity': 1.0, 'accuracy': 3.0},
                   {'validity': good}, required=('validity',))
assert result.reward == 0.25
assert not result.success
```

The missing accuracy component keeps its weight. If validity fails, its required
gate makes the reward zero. If any evaluator fails, return an explicit
`VerificationResult('error', None, False, {}, ('evaluator_failed',))`; the aggregate
then has no reward. Do not represent evaluator outages as missing agent artifacts.
Coverage and acceptance remain separate from the scalar reward.

## Trust and replay boundaries

The catalog is an operator-controlled inventory of **all** partitions. Export
rejects a record whose manifest differs from the catalog, so changing a test
record to claim `train` does not work against an unchanged catalog. An attacker
who can rewrite the entire catalog or omit held-out entries can defeat these
declarations. An isolated runner and independently managed evaluation assets are
required before use with self-modifying agents.

Episode hashes detect changed content, and a source fingerprint identifies the
exact relevant implementation files. They are not signatures. Export reconstructs
the inputs and reruns verification instead of trusting a saved success flag. When
the source fingerprint changes, replay using the recorded source revision; do not
silently replace provenance. CLI timestamps and run IDs describe actual local
executions. No generated runs or training examples are committed here.

## Command exit codes

| Code | Meaning |
|---|---|
| `0` | Command completed; a split audit found no declared overlaps |
| `1` | Split audit found duplicates or overlap |
| `2` | Invalid input, unsupported record, failed export eligibility, or filesystem error |

JSON input rejects duplicate keys and non-finite values, including numeric
exponent overflow. Successful command execution is separate from task success.

## Next integration

Use the [readiness audit](readiness-audit.md) to choose the first domain migration
and the [roadmap](roadmap.md) for production runner, training adapter, and candidate
promotion work. The next schema must also bind runtime/image digests, dependency
locks, tool and artifact contracts, budgets, source dataset releases, and verifier
reference-data identity. Those fields have not been implemented implicitly or
inferred from the historical archive.
