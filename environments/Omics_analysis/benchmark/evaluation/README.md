# Evaluation execution

Historical metrics are preserved under each task/run result package, not mixed with benchmark definitions or reference files. They refer to the originally submitted file set and may omit files recovered during migration.

See the PBMC [scorer guide](pbmc3k_benchmark/scripts_pbmc3k_benchmark_README.md) for layout support and the report-dependent scoring limitation. Other comparison scripts retain explicit positional argument interfaces. Obtain stored artifact paths from the result provenance and reference paths from the migration map, rather than assuming the old layout.

Future evaluation executions must record task/run identity, evaluator source/hash/version, actual input checksums and actual environment. Store new metrics under a new execution record. Do not overwrite the historical metrics.
