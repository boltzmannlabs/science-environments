# Execution scripts

## Comparison builder

`benchmarks/build_run_comparison.py` builds the run-to-run comparison from the recorded
evidence. It reads the metric files that each campaign left (Run-1 first-benchmark
metrics, the Run-2 campaign's evidence reports, the Run-3 measured-label reports, and
the Run-4 packages) and writes:

- [run_comparison.csv](../benchmark/run_comparison.csv) — one row per recorded
  measurement, each naming the file it was read from; derived values (medians over
  recorded per-refit values, differences between two recorded values) are marked in a
  `derivation` column.
- The tables between `run_comparison` markers in the
  [task benchmark pages](../benchmark/README.md#task-benchmarks) and
  [BENCHMARK_RUNS.md](../benchmark/BENCHMARK_RUNS.md).

Run it from the environment directory:

```bash
python3 scripts/benchmarks/build_run_comparison.py           # write CSV and tables
python3 scripts/benchmarks/build_run_comparison.py --check   # exit 1 on any drift
```

No number is typed into a table by hand and nothing is recomputed from raw predictions.
If a recorded metric file changes, `--check` fails; `tests/test_run_traceability.py`
runs that check. Generating tables documents evidence; it is not scientific validation.

## Original inference recipes

`benchmarks/00N_<Model>/inference.*` contains the original inference scripts retained
from the completed benchmark campaigns. These files are preserved byte-identically;
their source handles and SHA-256 hashes are in
[the provenance manifest](../results/benchmarks/PROVENANCE.json).

These are historical execution recipes with external data, model and runtime paths,
not standalone commands that work from a fresh clone. Consult the corresponding
[benchmark definition](../benchmark/README.md) and captured execution protocol before
use. This restructuring does not install their dependencies or rerun inference.

The Run-1 to Run-3 execution scripts (evaluation, freezing, replay and audit programs)
remain with their campaigns in the
[historical archive](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/scripts)
and are linked from [run_registry.json](../benchmark/run_registry.json).

The current knockout implementation and backend probe remain in [src/](../src/CONTRACTS.md).
