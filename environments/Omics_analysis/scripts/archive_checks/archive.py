"""Checks over the whole archive: documents, names, tasks and file contents."""
from __future__ import annotations
import ast
import json
import re
from collections import Counter
from collections.abc import Iterator
from pathlib import Path
from archive_checks.findings import Context, Finding, Findings, error
from archive_checks.records import TASK_FOLDER_NAME, existing_path, inside


REQUIRED_DOCS = ("README.md", "ENVIRONMENT_SPEC.md", "STATUS.md", "MODELS_AND_TOOLS.md",
                 "MIGRATION.md")

NON_PORTABLE_NAME = re.compile(r'[<>:"\\|?*\s]')

HOST_PATH = re.compile(r"/(?:home|Users|root)/[A-Za-z0-9_.-]+|~[\\/]\.sci|[A-Za-z]:\\Users\\")

MARKDOWN_LINK = re.compile(r"\[[^\]]*\]\(<?([^)\s>]+)>?\)")

EXTERNAL_LINK_PREFIXES = ("http://", "https://", "mailto:", "#")

SKIPPED_DIRECTORIES = frozenset({".git", "__pycache__"})

BINARY_SNIFF_BYTES = 8192


def check_documents(context: Context) -> Findings:
    """Each required document must exist and say something."""
    findings = Findings()
    for name in REQUIRED_DOCS:
        path, found = existing_path(context, name, name)
        findings += found
        if path is None:
            continue
        try:
            if not path.read_text(encoding="utf-8").strip():
                findings += error(name, "documentation is empty")
        except (OSError, UnicodeError) as exc:
            findings += error(name, f"cannot read documentation: {exc}")
    return findings


def check_portable_names(context: Context) -> Findings:
    """Names must be portable and symbolic links must stay inside the archive."""
    paths = [path for path in sorted(context.root.rglob("*"))
             if not SKIPPED_DIRECTORIES.intersection(path.relative_to(context.root).parts[:-1])]
    return Findings(errors=tuple(
        Finding(str(path.relative_to(context.root)), message)
        for path in paths
        for message in (
            ["name is not portable"] if NON_PORTABLE_NAME.search(path.name)
            or path.name.endswith(".") else [],
            ["symlink points outside environment"] if path.is_symlink()
            and not inside(path.resolve(), context.root) else [])
        if message))


def check_tasks(context: Context) -> tuple[Findings, int]:
    """Every task folder has a conventional name and a non-empty definition."""
    folders = [folder for folder in sorted((context.root / "tasks").glob("*")) if folder.is_dir()]
    findings = Findings()
    for folder in folders:
        label = str(folder.relative_to(context.root))
        definition = folder / "task.md"
        try:
            text = definition.read_text(encoding="utf-8") if definition.is_file() else ""
        except (OSError, UnicodeError):
            text = ""
        if not TASK_FOLDER_NAME.fullmatch(folder.name):
            findings += error(label, "task folder name must be TASK-NNN-<lowercase-kebab-slug>")
        if not text.strip():
            findings += error(label, "task definition is missing or empty: task.md")
    return findings, len(folders)


def text_files(context: Context) -> Iterator[tuple[Path, str]]:
    """Yield every file that decodes as UTF-8 text; binary files are skipped."""
    for path in sorted(context.root.rglob("*")):
        relative = path.relative_to(context.root)
        if not path.is_file() or SKIPPED_DIRECTORIES.intersection(relative.parts[:-1]):
            continue
        with path.open("rb") as handle:
            data = handle.read(BINARY_SNIFF_BYTES)
            if b"\0" not in data:
                data += handle.read()
        if b"\0" not in data:
            try:
                yield path, data.decode("utf-8")
            except UnicodeDecodeError:
                continue


def content_findings(label: str, text: str, directory: Path) -> tuple[list[Finding], int]:
    """Syntax, link and host-path findings for one text file, with its link count."""
    findings, links = [], 0
    if label.endswith(".json"):
        try:
            json.loads(text)
        except json.JSONDecodeError as exc:
            findings.append(Finding(label, f"cannot parse JSON file: {exc}"))
    if label.endswith(".py"):
        try:
            ast.parse(text, filename=label)
        except SyntaxError as exc:
            findings.append(Finding(label, f"cannot parse Python file: {exc}"))
    if label.endswith(".md"):
        broken, links = broken_links(label, text, directory)
        findings += broken
    findings += [Finding(label, f"host-specific path: {match.group(0)}")
                 for match in HOST_PATH.finditer(text)]
    return findings, links


def broken_links(label: str, text: str, directory: Path) -> tuple[list[Finding], int]:
    """Report local Markdown links whose target does not exist."""
    checked, broken = 0, []
    for match in MARKDOWN_LINK.finditer(text):
        target = match.group(1)
        if target.startswith(EXTERNAL_LINK_PREFIXES):
            continue
        checked += 1
        path_part = target.split("#", 1)[0]
        if path_part and not (directory / path_part).exists():
            broken.append(Finding(label, f"broken link: {target}"))
    return broken, checked


def check_file_contents(context: Context) -> tuple[Findings, dict[str, int]]:
    """Parse every JSON and Python file and check links and host paths in every text file."""
    findings, counts = [], Counter()
    for path, text in text_files(context):
        label = str(path.relative_to(context.root))
        counts["text_files"] += 1
        counts["json_files"] += label.endswith(".json")
        counts["python_files"] += label.endswith(".py")
        found, links = content_findings(label, text, path.parent)
        counts["links"] += links
        findings += found
    return Findings(errors=tuple(findings)), dict(counts)
