"""Checks of run records, their manifests and their result packages."""
from __future__ import annotations
from collections import Counter
from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import Any
from archive_checks.findings import Context, Finding, Findings, error, warning
from archive_checks.records import (
    RUN_ID_NAME, TASK_FOLDER_NAME, checksum_findings,
    entry_list, existing_path, hash_findings, inside, is_sha256,
    listed_targets, load_record, unlisted_files
)


RUN_MANIFESTS = (("inputs", "input_manifest_path"), ("scripts", "script_manifest_path"))

UNLISTED_RESULT_RECORDS = ("provenance.json", "REPORT.md", "evaluation/evaluation.json")

UNKNOWN_EXECUTION_FIELDS = ("started_at", "completed_at", "code_commit")

UNAVAILABLE = "unavailable"

PRESERVED_REFERENCE = "preserved_reference"


def script_folder(context: Context, run_dir: Path) -> Path:
    """The folder that holds the archived code of one run."""
    return context.root / "scripts" / "analysis" / run_dir.parent.name / run_dir.name


def script_location_findings(context: Context, run_dir: Path, target: Path) -> Findings:
    """A run may list only the code stored under its own script folder."""
    if inside(target, script_folder(context, run_dir).resolve()):
        return Findings()
    return error(str(target.relative_to(context.root)),
                "script is not stored under this run's script folder")


def snapshot_reference_findings(context: Context, run_dir: Path, entry: Mapping[str, Any],
                                path: str, label: str) -> Findings:
    """A snapshot reference must name a recorded run of the same task and lie under it."""
    reference = entry.get("snapshot_reference_run_id")
    if reference is None:
        return Findings()
    task_folder = run_dir.parent.name
    if not isinstance(reference, str) or (task_folder, reference) not in context.known_runs:
        return error(label, "snapshot_reference_run_id does not name a recorded run of "
                     f"this task: {reference}")
    if not path.startswith(f"runs/{task_folder}/{reference}/"):
        return error(label, f"input path does not lie under the snapshot reference run: {path}")
    return Findings()


def input_reference_findings(context: Context, run_dir: Path, entry: Mapping[str, Any],
                             label: str) -> Findings:
    """An input kept outside the run's own and its task's input folders must be a reference."""
    path = entry.get("path")
    if not isinstance(path, str):
        return Findings()
    findings = Findings()
    if entry.get("source_path") is None and not entry.get("note"):
        findings += error(label, f"input without source_path requires a note: {path}")
    target = (context.root / path).resolve()
    own_folders = ((run_dir / "input").resolve(),
                   (context.root / "tasks" / run_dir.parent.name).resolve())
    if any(inside(target, folder) for folder in own_folders):
        return findings
    if entry.get("availability") == PRESERVED_REFERENCE and entry.get("note"):
        return findings + snapshot_reference_findings(context, run_dir, entry, path, label)
    return findings + error(label, "input stored outside this run requires "
                           f"availability={PRESERVED_REFERENCE} and a note: {path}")


def check_manifest_entry(context: Context, run_dir: Path, key: str,
                         entry: Mapping[str, Any], label: str) -> Findings:
    """Check one manifest entry: stored file, checksums and where the file may live."""
    if entry.get("path") is None:
        if entry.get("availability") != UNAVAILABLE:
            return error(label, "null input path requires availability=unavailable")
        return warning(label, f"input unavailable: {entry.get('source_path')}")
    target, findings = existing_path(context, entry.get("path"), label)
    findings += checksum_findings(context, target, entry, label)
    if target is None:
        return findings
    if key == "scripts":
        findings += script_location_findings(context, run_dir, target)
    if key == "inputs":
        findings += input_reference_findings(context, run_dir, entry, label)
    return findings


def check_manifest(context: Context, run: Mapping[str, Any], run_dir: Path, key: str,
                   field: str) -> tuple[Findings, int]:
    """Check one input or script manifest of a run; also return its entry count."""
    label = f"{run_dir.relative_to(context.root)}/{field.replace('_path', '')}.json"
    path, findings = existing_path(context, run.get(field), label)
    record, loaded = load_record(path, label)
    findings += loaded
    for name in ("task_id", "run_id"):
        if record and record.get(name) != run.get(name):
            findings += error(label, f"{key} manifest {name} mismatch")
    entries, listed = entry_list(record, key, label)
    findings += listed
    if record and not entries:
        findings += warning(label, f"no preserved {key}; historical evidence incomplete")
        if record.get("availability") != UNAVAILABLE:
            findings += error(label, f"{key} list is empty; availability must be '{UNAVAILABLE}'")
    for entry in entries:
        findings += check_manifest_entry(context, run_dir, key, entry, label)
    folder = run_dir / "input" if key == "inputs" else script_folder(context, run_dir)
    findings += unlisted_files(context, folder, listed_targets(context, entries),
                               f"unlisted {key[:-1]} file")
    return findings, len(entries)


def task_folder_findings(context: Context, run: Mapping[str, Any], run_dir: Path,
                         label: str) -> Findings:
    """The run folder, the task definition and task_id must name the same task."""
    target, findings = existing_path(context, run.get("task_path"), label)
    match = TASK_FOLDER_NAME.fullmatch(run_dir.parent.name)
    same_task = run.get("task_path") == f"tasks/{run_dir.parent.name}/task.md"
    if not same_task or match is None or match.group(1) != run.get("task_id"):
        findings += error(label, "task folder does not match task/run identifier layout")
    return findings


def identity_findings(context: Context, run: Mapping[str, Any], run_dir: Path,
                      label: str) -> Findings:
    """Check the run identity against the folder that holds the record."""
    run_id = run.get("run_id")
    findings = Findings()
    if isinstance(run_id, str):
        if run_id != run_dir.name:
            findings += error(label, "run_id does not match run folder")
        if not RUN_ID_NAME.fullmatch(run_id):
            findings += error(label, f"run_id must have the form RUN-YYYYMMDD-NNN: {run_id}")
    return findings + task_folder_findings(context, run, run_dir, label)


def stored_configuration_findings(context: Context, run: Mapping[str, Any],
                                 label: str) -> Findings:
    """Check a configuration file that is present in the archive."""
    target, findings = existing_path(context, run.get("config_path"), label)
    findings += hash_findings(context, target, run.get("config_sha256"), label)
    if target is None:
        return findings
    settings, loaded = load_record(target, label)
    findings += loaded
    for key in ("task_id", "run_id"):
        if settings and settings.get(key) != run.get(key):
            findings += error(label, f"configuration {key} mismatch")
    if "config_id" in run and settings.get("config_id") != run["config_id"]:
        findings += error(label, "configuration config_id mismatch")
    if not settings.get("config_id") or not settings.get("config_version"):
        findings += error(label, "configuration needs config_id and config_version")
    return findings


def configuration_findings(context: Context, run: Mapping[str, Any], label: str) -> Findings:
    """A run names its configuration; an unavailable configuration file must be explained."""
    if run.get("config_path") is None:
        findings = Findings()
        if not is_sha256(run.get("config_sha256")):
            findings += error(label, "config_path is null; config_sha256 must still be "
                           "a lowercase SHA256")
        if not run.get("limitations"):
            findings += error(label, "config_path is null; a limitations entry must explain "
                           "the unavailable configuration")
        return findings
    return stored_configuration_findings(context, run, label)


def limitation_findings(run: Mapping[str, Any], label: str) -> Findings:
    """Unknown execution facts must stay explained in the run record."""
    limitations = run.get("limitations")
    explained = isinstance(limitations, list) and bool(limitations) and all(
        isinstance(item, str) and item for item in limitations)
    unknown = any(run.get(key) is None for key in UNKNOWN_EXECUTION_FIELDS)
    if unknown and not explained:
        return error(label, "execution fields are null; limitations must explain what is unknown")
    return Findings()


def check_artifact(context: Context, result: Path, artifact: Mapping[str, Any],
                   label: str) -> Findings:
    """Check one artifact: stored file, checksums and recorded original name."""
    target, findings = existing_path(context, artifact.get("path"), label, base=result)
    findings += checksum_findings(context, target, artifact, label)
    if "original_sha256" in artifact and not is_sha256(artifact["original_sha256"]):
        findings += error(label, "original_sha256 must be a lowercase SHA256")
    if not artifact.get("original_filename"):
        findings += error(label, "artifact original_filename is required")
    return findings


def check_result(context: Context, result: Path, run: Mapping[str, Any]) -> tuple[Findings, int]:
    """Check a result package's provenance, artifacts and checksums against its run."""
    label = str(result.relative_to(context.root))
    record, findings = load_record(result / "provenance.json", label)
    if not record:
        return findings, 0
    for key in ("task_id", "run_id", "config_id", "config_sha256"):
        if record.get(key) != run.get(key):
            findings += error(label, f"provenance {key} mismatch")
    run_file = context.root / "runs" / result.parent.name / result.name / "run.json"
    linked, found = existing_path(context, record.get("run_path"), label)
    findings += found
    if linked is not None and linked != run_file.resolve():
        findings += error(label, "provenance run_path mismatch")
    artifacts, listed = entry_list(record, "artifacts", label)
    findings += listed
    for artifact in artifacts:
        findings += check_artifact(context, result, artifact, label)
    known = listed_targets(context, artifacts, base=result)
    known += [result / name for name in UNLISTED_RESULT_RECORDS]
    findings += unlisted_files(context, result, known, "unlisted result file")
    return findings, len(artifacts)


def check_run(context: Context, run_file: Path) -> tuple[Findings, Mapping[str, Any], Counter]:
    """Check one run record together with its manifests and its result package."""
    label = str(run_file.relative_to(context.root))
    run_dir = run_file.parent
    run, findings = load_record(run_file, label)
    for key in ("task_id", "run_id", "status"):
        if not isinstance(run.get(key), str) or not run[key]:
            findings += error(label, f"{key} is required")
    if not run:
        return findings, run, Counter()
    findings += identity_findings(context, run, run_dir, label)
    findings += configuration_findings(context, run, label)
    findings += limitation_findings(run, label)
    counts = Counter()
    for key, field in RUN_MANIFESTS:
        manifest, count = check_manifest(context, run, run_dir, key, field)
        findings += manifest
        counts[key] += count
    result, found = existing_path(context, run.get("result_path"), label, directory=True)
    findings += found
    if result is not None:
        if result != (context.root / "results" / run_dir.parent.name / run_dir.name).resolve():
            findings += error(label, "result folder does not match task/run folder identity")
        package, count = check_result(context, result, run)
        findings += package
        counts["results"] += 1
        counts["artifacts"] += count
    return findings, run, counts


def orphan_results(context: Context, claimed: Sequence[Path]) -> Findings:
    """A result package without a run record is an orphan."""
    return Findings(errors=tuple(
        Finding(str(path.parent.relative_to(context.root)), "orphan result has no run record")
        for path in sorted((context.root / "results").glob("*/*/provenance.json"))
        if path.parent.resolve() not in claimed))


def orphan_script_folders(context: Context) -> Findings:
    """Archived code for a run that has no run record is an orphan."""
    return Findings(errors=tuple(
        Finding(str(folder.relative_to(context.root)), "orphan script folder has no run record")
        for folder in sorted((context.root / "scripts" / "analysis").glob("*/*"))
        if folder.is_dir() and not (context.root / "runs" / folder.parent.name
                                    / folder.name / "run.json").is_file()))


def check_runs(context: Context) -> tuple[Findings, dict[str, int]]:
    """Check every run record, its manifests and its result package."""
    run_files = sorted((context.root / "runs").glob("*/*/run.json"))
    if not run_files:
        return error("runs", "no run records found"), {"runs": 0}
    findings, counts, seen, claimed = Findings(), Counter(), set(), []
    for run_file in run_files:
        found, run, run_counts = check_run(context, run_file)
        findings += found
        counts += run_counts
        counts["runs"] += 1
        identity = (run.get("task_id"), run.get("run_id"))
        if all(isinstance(part, str) for part in identity):
            if identity in seen:
                label = str(run_file.relative_to(context.root))
                findings += error(label, "duplicate run identity")
            seen.add(identity)
        if isinstance(run.get("result_path"), str):
            claimed.append((context.root / run["result_path"]).resolve())
    orphans = orphan_results(context, claimed) + orphan_script_folders(context)
    return findings + orphans, dict(counts)
