"""Checks of migration_map.json and its comparison with git."""
from __future__ import annotations
import hashlib
import subprocess
from collections.abc import Mapping
from pathlib import Path
from typing import Any
from archive_checks.findings import Context, Finding, Findings, GitError, error, warning
from archive_checks.records import (
    entry_list, existing_path, hash_findings,
    published_checksum
)


PRESERVED_FILE_KIND = "original_file_preserved"

GIT_TIMEOUT_SECONDS = 120


def map_entry_index(context: Context, record: Mapping[str, Any]) -> dict[Path, Mapping[str, Any]]:
    """Index the map by the files it describes, so run records can be compared with it."""
    mapped = [(entry.get("new_path"), entry) for entry in record.get("files", [])]
    kept = [entry for entry in record.get("recovered_files", [])
            if not entry.get("replaced_by_reference")]
    mapped += [(entry.get("current_path") or entry.get("path"), entry) for entry in kept]
    return {(context.root / path).resolve(): entry
            for path, entry in mapped if isinstance(path, str)}


def label_findings(entry: Mapping[str, Any], label: str) -> Findings:
    """An entry that calls a file preserved must not record a modified copy."""
    modified = "current_sha256" in entry and entry["current_sha256"] != entry.get("sha256")
    if entry.get("kind") == PRESERVED_FILE_KIND and modified:
        return error(label, f"kind {PRESERVED_FILE_KIND} but the published copy differs "
                     f"from the source: {entry.get('new_path')}")
    return Findings()


def check_recovered_file(context: Context, entry: Mapping[str, Any], label: str) -> Findings:
    """A recovered file is stored once; a duplicate may be replaced by a checksum reference."""
    reference = entry.get("replaced_by_reference")
    if not isinstance(reference, str):
        target, findings = existing_path(
            context, entry.get("current_path") or entry.get("path"), label)
        return findings + hash_findings(context, target, published_checksum(entry), label)
    target, findings = existing_path(context, reference, label)
    if target is None:
        return findings
    try:
        same = context.hasher(target) == entry.get("sha256")
    except OSError as exc:
        return error(label, f"cannot hash file: {exc}")
    return Findings() if same else error(
        label, f"replaced_by_reference does not match the source checksum: {reference}")


def check_map_entry(context: Context, entry: Mapping[str, Any], section: str,
                    label: str) -> Findings:
    """Check one entry of the recovered-file, evaluator-relocation and run sections."""
    if section == "recovered_files":
        return check_recovered_file(context, entry, label)
    if section == "evaluation_layout_migrations":
        target, findings = existing_path(context, entry.get("to"), label)
        return findings + hash_findings(context, target, entry.get("sha256"), label)
    return sum((existing_path(context, entry.get(key), f"{label} {key}", directory=is_dir)[1]
                for key, is_dir in (("run_path", False), ("result_path", True))), Findings())


def check_map_targets(context: Context, record: Mapping[str, Any], label: str) -> Findings:
    """Directories that identifier and folder migrations point to must exist."""
    findings = Findings()
    for entry in entry_list(record, "identifier_migrations", label)[0]:
        for key in ("task_directory", "run_directory", "result_directory"):
            if isinstance(entry.get(key), dict):
                findings += existing_path(context, entry[key].get("to"), f"{label} {key}",
                                          directory=True)[1]
    for entry in entry_list(record, "folder_slug_migrations", label)[0]:
        findings += existing_path(context, f"tasks/{entry.get('to')}", f"{label} folder_slug",
                                  directory=True)[1]
    return findings


def check_migration_map(
        context: Context, record: Mapping[str, Any]) -> tuple[Findings, dict[str, int]]:
    """Check every path and checksum that migration_map.json records."""
    label = "migration"
    entries, listed = entry_list(record, "files", label)
    findings = listed + sum((label_findings(entry, label) for entry in entries), Findings())
    for entry in entries:
        target, found = existing_path(context, entry.get("new_path"), label)
        findings += found + hash_findings(context, target, published_checksum(entry), label)
    for section in ("recovered_files", "evaluation_layout_migrations", "runs"):
        entries, listed = entry_list(record, section, label)
        findings += listed + sum(
            (check_map_entry(context, entry, section, label) for entry in entries), Findings())
    sanitization = record.get("path_sanitization")
    entries, listed = entry_list(sanitization if isinstance(sanitization, dict) else {},
                                 "changed_files", label)
    findings += listed
    for entry in entries:
        findings += existing_path(context, entry.get("path"), label)[1]
    findings += check_map_targets(context, record, label)
    counts = {"map_files": len(record.get("files", [])),
              "recovered_files": len(record.get("recovered_files", []))}
    return findings, counts


def git(root: Path, *args: str) -> bytes:
    """Run one read-only git command in the archive's repository."""
    try:
        completed = subprocess.run(["git", "-C", str(root), *args], capture_output=True,
                                   timeout=GIT_TIMEOUT_SECONDS, check=False)
    except (OSError, subprocess.SubprocessError) as exc:
        raise GitError(f"git could not be run ({exc})") from exc
    if completed.returncode != 0:
        lines = completed.stderr.decode("utf-8", "replace").strip().splitlines()
        raise GitError(lines[0] if lines else f"git {args[0]} failed")
    return completed.stdout


def git_blobs(root: Path, ref: str) -> tuple[dict[str, bytes], str]:
    """Return the files tracked at ``ref`` under the archive root, with their contents."""
    try:
        prefix = git(root, "rev-parse", "--show-prefix").decode("utf-8").strip()
        # --full-name keeps paths relative to the repository root from any subdirectory.
        listing = git(root, "ls-tree", "-r", "-z", "--full-name", f"{ref}^{{commit}}", "--", ".")
        contents = {}
        blob_ids = {item.split(b"\t", 1)[0].split()[2]
                    for item in listing.split(b"\0") if item}
        for blob_id in blob_ids:
            contents[blob_id] = git(root, "cat-file", "blob", blob_id.decode())
    except GitError as exc:
        return {}, str(exc)
    tree = {}
    for item in listing.split(b"\0"):
        if item:
            meta, path = item.split(b"\t", 1)
            name = path.decode("utf-8")
            relative = name[len(prefix):] if name.startswith(prefix) else name
            tree[relative] = contents[meta.split()[2]]
    return tree, ""


def check_base_sources(
        root: Path, record: Mapping[str, Any],
        base_ref: str | None) -> tuple[Findings, dict[str, int]]:
    """Compare pre-migration checksums with git when the base commit is available."""
    counts = {"base_verified": 0, "base_mismatched": 0, "base_not_found": 0}
    ref = base_ref or record.get("base_commit")
    if not isinstance(ref, str) or not ref:
        return Findings(), {}
    if ref.startswith("-"):
        return warning("migration", f"base ref rejected: {ref}"), counts
    blobs, problem = git_blobs(root, ref)
    if problem:
        return warning("migration", "source checksums were not verified against git: "
                       f"{problem}. Fetch the branch that contains base commit {ref[:12]} "
                       "or pass --base-ref."), counts
    errors, warnings = [], []
    for entry in entry_list(record, "files", "migration")[0]:
        old = entry.get("old_path")
        if not isinstance(old, str) or old not in blobs:
            counts["base_not_found"] += 1
            warnings.append(Finding(
                "migration", f"source path not found at base ref {ref[:12]}: {old}"))
        elif hashlib.sha256(blobs[old]).hexdigest() == entry.get("sha256"):
            counts["base_verified"] += 1
        else:
            counts["base_mismatched"] += 1
            errors.append(Finding(
                "migration", f"source checksum mismatch at base ref {ref[:12]}: {old}"))
    return Findings(tuple(errors), tuple(warnings)), counts
