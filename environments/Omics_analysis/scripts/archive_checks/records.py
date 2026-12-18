"""Helpers for reading record files, resolving paths and comparing checksums."""
from __future__ import annotations
import hashlib
import json
import re
from collections.abc import Iterable, Mapping
from pathlib import Path
from typing import Any
from archive_checks.findings import Context, Finding, Findings, error


TASK_FOLDER_NAME = re.compile(r"^(TASK-\d{3})-[a-z0-9]+(?:-[a-z0-9]+)*$")

RUN_ID_NAME = re.compile(r"^RUN-\d{8}-\d{3}$")

SHA256 = re.compile(r"^[0-9a-f]{64}$")

READ_CHUNK_BYTES = 1024 * 1024


def file_hash(path: Path) -> str:
    """Hash large datasets without loading them into memory."""
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(READ_CHUNK_BYTES), b""):
            digest.update(block)
    return digest.hexdigest()


def is_sha256(value: Any) -> bool:
    return isinstance(value, str) and bool(SHA256.fullmatch(value))


def inside(target: Path, directory: Path) -> bool:
    return target == directory or directory in target.parents


def published_checksum(entry: Mapping[str, Any]) -> Any:
    """The checksum of a file as published: the current one for a modified copy."""
    return entry.get("current_sha256") or entry.get("sha256")


def existing_path(context: Context, value: Any, label: str, base: Path | None = None,
                  directory: bool = False) -> tuple[Path | None, Findings]:
    """Resolve a repository-relative path that must exist, or explain why it cannot."""
    if not isinstance(value, str) or not value:
        return None, error(label, "required relative path is missing")
    if Path(value).is_absolute():
        return None, error(label, "path must be relative to the environment")
    anchor = (base or context.root).resolve()
    target = (anchor / value).resolve()
    if not inside(target, anchor) or not inside(target, context.root):
        return None, error(label, "path resolves outside its allowed directory")
    if not (target.is_dir() if directory else target.is_file()):
        kind = "directory" if directory else "file"
        return None, error(label, f"missing {kind}: {value}")
    return target, Findings()


def load_record(path: Path | None, label: str) -> tuple[Mapping[str, Any], Findings]:
    """Load a JSON file that must hold an object."""
    if path is None:
        return {}, Findings()
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        return {}, error(label, f"cannot read JSON: {exc}")
    if not isinstance(value, dict):
        return {}, error(label, "JSON must be an object")
    return value, Findings()


def entry_list(record: Mapping[str, Any], key: str,
               label: str) -> tuple[list[Mapping[str, Any]], Findings]:
    """Return the object entries of a list-valued key and report anything else."""
    values = record.get(key)
    if not isinstance(values, list):
        return [], error(label, f"{key} must be a list")
    if not all(isinstance(value, dict) for value in values):
        return [value for value in values if isinstance(value, dict)], error(
            label, f"each {key} entry must be an object")
    return list(values), Findings()


def listed_targets(context: Context, entries: Iterable[Mapping[str, Any]],
                   base: Path | None = None) -> list[Path]:
    """Absolute paths of the manifest or provenance entries that name a stored file."""
    anchor = (base or context.root).resolve()
    return [(anchor / entry["path"]).resolve() for entry in entries
            if isinstance(entry.get("path"), str)]


def unlisted_files(context: Context, folder: Path, known: Iterable[Path],
                   message: str) -> Findings:
    """Report files that sit in a folder but are absent from the record describing it."""
    if not folder.is_dir():
        return Findings()
    listed = set(known)
    return Findings(errors=tuple(
        Finding(str(file.relative_to(context.root)), f"{message}: {file.name}")
        for file in sorted(folder.rglob("*"))
        if file.is_file() and file.resolve() not in listed))


def checksum_findings(context: Context, target: Path | None, entry: Mapping[str, Any],
                      label: str) -> Findings:
    """Check a record entry's checksums against its file and against the migration map."""
    recorded = entry.get("sha256")
    if not is_sha256(recorded):
        return error(label, "a lowercase SHA256 checksum is required")
    if target is None:
        return Findings()
    try:
        actual = context.hasher(target)
    except OSError as exc:
        return error(label, f"cannot hash file: {exc}")
    if actual != recorded:
        return error(label, "checksum mismatch")
    return map_cross_check(context, target, entry, label)


def map_cross_check(context: Context, target: Path, entry: Mapping[str, Any],
                    label: str) -> Findings:
    """A file that migration_map.json also lists must carry the same two checksums."""
    mapped = context.map_entries.get(target)
    if mapped is None:
        return Findings()
    findings = Findings()
    if published_checksum(mapped) != entry.get("sha256"):
        findings += error(label, "recorded checksum differs from the published checksum "
                       "in migration_map.json")
    if "original_sha256" in entry and entry["original_sha256"] != mapped.get("sha256"):
        findings += error(label, "original_sha256 differs from the source checksum in "
                       "migration_map.json")
    return findings


def hash_findings(context: Context, target: Path | None, expected: Any, label: str) -> Findings:
    """Compare a file with one recorded checksum."""
    if not is_sha256(expected):
        return error(label, "a lowercase SHA256 checksum is required")
    if target is None:
        return Findings()
    try:
        actual = context.hasher(target)
    except OSError as exc:
        return error(label, f"cannot hash file: {exc}")
    return Findings() if actual == expected else error(label, "checksum mismatch")
