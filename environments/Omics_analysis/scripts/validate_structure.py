"""Read-only structural and integrity checks for the historical Omics archive.

What it checks
  JSON and Python syntax, documentation links, host-specific paths, the task,
  run, result and manifest records, the checksum of every referenced file, and
  migration_map.json. Paths in run records and manifests are relative to the
  environment root; artifact paths are relative to their result package.
  ``profile://`` and ``runtime://`` references are descriptive metadata and are
  never opened.

What it does not do
  It never executes recovered analysis or evaluator code and never writes to the
  archive. A pass means the archive is internally consistent. It is not a
  scientific revalidation and not proof that any analysis is reproducible.

Checksum fields
  In run records, ``sha256`` is always the checksum of the file as published and
  ``original_sha256`` is the checksum before local paths were removed. In
  migration_map.json the same pair is stored as ``current_sha256`` (published)
  and ``sha256`` (before the migration). This script checks that both agree for
  every file that appears in a run record and in the map.

Source checksums
  The map's pre-migration checksums are compared with git only when its
  ``base_commit`` (or the commit given with ``--base-ref``) is available locally.
  Otherwise the script reports a warning, and the remaining checks still run.

Usage, from the repository root:
  python3 -B environments/Omics_analysis/scripts/validate_structure.py [--json]

The checks themselves live in the ``archive_checks`` package beside this file.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Mapping, Sequence
from functools import lru_cache
from pathlib import Path
from typing import Any

from archive_checks.archive import check_documents, check_file_contents, check_portable_names, check_tasks
from archive_checks.findings import Context
from archive_checks.migration import check_base_sources, check_migration_map, map_entry_index
from archive_checks.records import file_hash, load_record
from archive_checks.runs import check_runs

PASS_MESSAGE = "PASS (structure/integrity only; no scientific rerun)"
SUMMARY_ITEMS = (("runs", "runs"), ("artifacts", "artifacts"), ("links", "links"),
                 ("json_files", "JSON files"), ("python_files", "Python files"))


def validate(root: Path, base_ref: str | None = None) -> dict[str, Any]:
    """Return validation findings without modifying the archive."""
    resolved = Path(root).resolve()
    if not resolved.is_dir():
        return {"errors": [f"{root}: environment root not found"], "warnings": [], "counts": {}}
    migration, findings = load_record(resolved / "migration_map.json", "migration")
    runs = frozenset((path.parent.parent.name, path.parent.name)
                     for path in (resolved / "runs").glob("*/*/run.json"))
    context = Context(resolved, lru_cache(maxsize=None)(file_hash),
                      map_entry_index(Context(resolved, file_hash, {}, runs), migration)
                      if isinstance(migration, Mapping) and migration else {}, runs)
    errors, counts = findings, {}
    errors += check_documents(context)
    errors += check_portable_names(context)
    found, counts["tasks"] = check_tasks(context)
    errors += found
    found, run_counts = check_runs(context)
    errors += found
    counts.update(run_counts)
    found, content_counts = check_file_contents(context)
    errors += found
    counts.update(content_counts)
    if migration:
        found, map_counts = check_migration_map(context, migration)
        errors += found
        counts.update(map_counts)
    found, base_counts = check_base_sources(resolved, migration, base_ref)
    return {"errors": [str(finding) for finding in (errors + found).errors],
            "warnings": [str(finding) for finding in (errors + found).warnings],
            "counts": {**counts, **base_counts}}


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1],
                        help="environment directory to check")
    parser.add_argument("--json", action="store_true", help="print machine-readable findings")
    parser.add_argument("--base-ref", help="git commit holding the files before the migration "
                        "(default: base_commit from migration_map.json)")
    args = parser.parse_args(argv)
    result = validate(args.root, args.base_ref)
    if args.json:
        sys.stdout.write(json.dumps(result, indent=2) + "\n")
    else:
        counts = result["counts"]
        summary = ", ".join(f"{counts.get(key, 0)} {label}" for key, label in SUMMARY_ITEMS)
        sys.stdout.write(f"Checked {summary}\n")
        for severity in ("errors", "warnings"):
            sys.stdout.writelines(f"{severity.upper()}: {line}\n" for line in result[severity])
        sys.stdout.write("FAIL\n" if result["errors"] else PASS_MESSAGE + "\n")
    return 1 if result["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
