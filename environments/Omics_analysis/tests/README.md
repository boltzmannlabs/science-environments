# Omics tests

Run from the repository root with either runner:

```bash
python3 -B -m pytest environments/Omics_analysis/tests -q -p no:cacheprovider
python3 -B -m unittest discover -s environments/Omics_analysis/tests -p 'test_*.py'
```

- `test_validate_structure.py` holds the contract tests for [the archive validator](../scripts/validate_structure.py). Each test builds a small synthetic archive in a temporary directory and breaks one rule. Standard library only; git is needed for the few tests of the base-commit comparison and they are skipped without it.
- `test_pbmc_scorer.py` holds the contract tests for the repaired PBMC scorer under `benchmark/evaluation/pbmc3k_benchmark/`. They need numpy and pandas and are skipped when either is missing.

Neither module reads the archived outputs, runs a recovered analysis or rescores anything. Passing tests show that the validator and the scorer behave as specified on fixtures; they are not a scientific validation and say nothing about reproducibility. The current result is recorded under "Validation" in [STATUS.md](../STATUS.md#validation).
