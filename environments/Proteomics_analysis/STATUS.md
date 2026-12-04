# Proteomics Analysis Status

Updated: 2026-12-04. Status: **technically_validated — public paths and archived metadata checked**.

## Available

- Seven label-free proteomics tasks covering QC, imputation, normalization, quantification and differential abundance.
- Fourteen dated execution/result packages with model labels, timing evidence, input manifests, reports and provenance.
- Thirty code files: 16 historical script copies and 14 recovered execution cells.
- Benchmark definitions, reference datasets, evaluators and saved scores linked from the [README](README.md#benchmark-results).

## Validation

Structural checks cover all 14 run/result packages and seven benchmark definitions, managed paths, checksums, Python/JSON syntax and local documentation links. All seven evaluator entry points previously passed command-line help/import checks with their task-specific helpers. The 14 scores remain saved historical results; no analyses or benchmark evaluations were recomputed for the public-copy updates.

Public-copy checks passed after path/setup changes and privacy sanitization. No hardcoded account home paths, private profile locations or private session identifiers remain in the published files. All 30 archived Python files parse; isolated path-binding checks cover the 23 edited files and their environment overrides without executing scientific statements. All 14 run/provenance packages have consistent published checksums and resolving links.

The [sanitization record](runs/sanitization.json) distinguishes original and published hashes. Input datasets, numerical analysis outputs, saved benchmark JSON and evaluator/reference code retain their contents. Three historical analysis reports have input-path text redactions only. Private originals are retained outside the published repository without exposing their locations. New scratch outputs and Python bytecode are excluded from version control.

## Known limitations

Original code revisions and complete runtime/environment snapshots are not available for every execution. Analysis settings are documented in saved manifests, reports and scripts. Script copies use repository-relative paths and optional environment overrides, but persistent interpreter state, intermediate-file dependencies and historical runtime requirements still need review before execution. Event logs are reconstructed message indexes rather than original terminal-output logs. Structural checks do not establish independent scientific validity.

See [execution evidence](runs/README.md), [code dependencies](scripts/README.md), [models and tools](MODELS_AND_TOOLS.md), and [scoring interpretation](benchmark/SCORING.md).
