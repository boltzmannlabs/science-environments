# Proteomics Analysis Status

Updated: 2026-12-10. Status: **technically_validated — public paths and archived metadata checked (archival checks only; not a scientific validation)**.

## Available

- Seven label-free proteomics tasks covering QC, imputation, normalization, quantification and differential abundance.
- Fourteen dated execution/result packages with model labels, timing evidence, input manifests, reports and provenance.
- Thirty code files: 16 historical script copies and 14 recovered execution cells.
- Benchmark definitions, reference datasets, evaluators and saved scores linked from the [README](README.md#benchmark-results).

## Validation

**Archival validation only.** These checks confirm that the published archive is internally consistent. They are not a scientific re-execution or a scientific validation: no analysis script was run and no benchmark was re-scored to produce them.

The checks are reproducible with [tests/validate_archive.py](tests/README.md). From the repository root:

```bash
python3 environments/Proteomics_analysis/tests/validate_archive.py
python3 environments/Proteomics_analysis/tests/validate_archive.py --evaluator-help   # also needs the evaluator dependencies
```

The script exits with status 0 only if every check passes. It covers:
- all 14 run/result packages and seven task, benchmark-definition and evaluator folders;
- JSON/JSONL and Python syntax (parsed, not executed);
- task and run identifiers against folder names;
- every recorded SHA-256 in run records, input and script manifests, execution evidence and provenance;
- the migration map and sanitization record;
- static path-binding checks of the 23 edited scripts;
- local documentation links;
- the absence of private account paths;
- the presence of the historical limitations listed below.

With `--evaluator-help`, it also confirms that each of the seven evaluators starts and prints its help text. See [tests/README.md](tests/README.md) for each check and for how to update records after a change.

The 14 scores remain saved historical results; no analyses or benchmark evaluations were recomputed for the migration or the public-copy updates. Files edited after the migration and sanitization records are listed, with reasons, in [tests/post_record_changes.json](tests/post_record_changes.json).

The [sanitization record](runs/sanitization.json) distinguishes original and published hashes. Input datasets, numerical analysis outputs, saved benchmark JSON and evaluator/reference code retain their contents. Three historical analysis reports have input-path text redactions only. Private originals are retained outside the published repository without exposing their locations. New scratch outputs and Python bytecode are excluded from version control.

## Known limitations

Original code revisions and complete runtime/environment snapshots are not available for every execution. Analysis settings are documented in saved manifests, reports and scripts. Script copies use repository-relative paths and optional environment overrides, but persistent interpreter state, intermediate-file dependencies and historical runtime requirements still need review before execution. Event logs are reconstructed message indexes rather than original terminal-output logs. Structural checks do not establish independent scientific validity.

See [execution evidence](runs/README.md), [code dependencies](scripts/README.md), [models and tools](MODELS_AND_TOOLS.md), and [scoring interpretation](benchmark/SCORING.md).
