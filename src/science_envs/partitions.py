"""Audit declared instance, input, and source-group separation.

An empty diagnostic list does not prove absence of semantic contamination.
Domain-specific grouping, near-duplicate detection, and lineage review remain
necessary. Source group identifiers have global scope across environments.
"""

from __future__ import annotations

from collections import defaultdict
from typing import Iterable

from .contracts import TaskManifest, ValidationError


def audit_partitions(manifests: Iterable[TaskManifest]) -> list[dict]:
    """Return deterministic diagnostics without changing assignments.

    Duplicate identity is always an error. Repeated inputs and source groups
    are reported when they cross any split boundary, including dev/test.
    Diagnostics contain ``code``, ``key``, ``instances``, and ``splits``.
    """
    identities: dict[tuple[str, str], list[TaskManifest]] = defaultdict(list)
    inputs: dict[str, list[TaskManifest]] = defaultdict(list)
    groups: dict[str, list[TaskManifest]] = defaultdict(list)
    for manifest in manifests:
        if not isinstance(manifest, TaskManifest):
            raise ValidationError("audit_partitions requires TaskManifest records")
        identities[(manifest.environment_id, manifest.instance_id)].append(manifest)
        inputs[manifest.input_sha256].append(manifest)
        groups[manifest.source_group_id].append(manifest)

    findings = []
    for code, buckets in (
        ("duplicate_instance", identities),
        ("input_overlap", inputs),
        ("source_group_overlap", groups),
    ):
        for key, records in sorted(buckets.items()):
            splits = sorted({record.split for record in records})
            failed = len(records) > 1 if code == "duplicate_instance" else len(splits) > 1
            if failed:
                findings.append({
                    "code": code,
                    "key": list(key) if isinstance(key, tuple) else key,
                    "instances": sorted(
                        [{"environment_id": r.environment_id, "instance_id": r.instance_id}
                         for r in records],
                        key=lambda r: (r["environment_id"], r["instance_id"]),
                    ),
                    "splits": splits,
                })
    return findings
