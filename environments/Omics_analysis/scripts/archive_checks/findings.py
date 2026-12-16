"""Messages and the shared context produced by the archive checks."""
from __future__ import annotations
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class Finding:
    """One message about one file or record."""

    label: str
    message: str

    def __str__(self) -> str:
        return f"{self.label}: {self.message}"


@dataclass(frozen=True)
class Findings:
    """Errors and warnings produced by one check. Instances are never modified."""

    errors: tuple[Finding, ...] = ()
    warnings: tuple[Finding, ...] = ()

    def __add__(self, other: Findings) -> Findings:
        return Findings(self.errors + other.errors, self.warnings + other.warnings)


@dataclass(frozen=True)
class Context:
    """The archive under validation, with a checksum cache that lives for one run."""

    root: Path
    hasher: Callable[[Path], str]
    map_entries: Mapping[Path, Mapping[str, Any]]
    known_runs: frozenset[tuple[str, str]]


class GitError(Exception):
    """A git command failed or git is not available."""


def error(label: str, message: str) -> Findings:
    return Findings(errors=(Finding(label, message),))


def warning(label: str, message: str) -> Findings:
    return Findings(warnings=(Finding(label, message),))
