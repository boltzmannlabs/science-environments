"""Contract tests for the read-only Omics archive validator.

Every test builds a small synthetic archive in a temporary directory and breaks
exactly one rule, so no test reads the real archive. The tests cover archive
organisation, record identities, paths and checksums only. They do not execute
recovered analysis code, do not rescore anything and say nothing about
scientific validity or reproducibility. Standard library only.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from types import ModuleType
from typing import Any
import unittest


SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
MODULE_PATH = SCRIPTS / "validate_structure.py"
# Importing the validator must not leave compiled bytecode in the archive.
sys.dont_write_bytecode = True
# The entry point imports its checks from the package beside it.
sys.path.insert(0, str(SCRIPTS))
module: ModuleType = importlib.import_module("validate_structure")

DOCS = ("README.md", "ENVIRONMENT_SPEC.md", "STATUS.md", "MODELS_AND_TOOLS.md", "MIGRATION.md")
GIT_IDENTITY = ("-c", "user.name=test", "-c", "user.email=test@example.com")


class StructureTests(unittest.TestCase):
    """One synthetic archive per test, laid out like the real one."""

    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        for name in DOCS:
            self.write(name, "Meaningful documentation\n")
        self.task_id = "TASK-001"
        self.task_folder = f"{self.task_id}-example"
        self.run_id = "RUN-20261101-001"
        self.identity = {"task_id": self.task_id, "run_id": self.run_id}
        self.run_dir = f"runs/{self.task_folder}/{self.run_id}"
        self.result_dir = f"results/{self.task_folder}/{self.run_id}"
        self.script_dir = f"scripts/analysis/{self.task_folder}/{self.run_id}"
        self.input_path = f"{self.run_dir}/input/example.csv"
        self.script_path = f"{self.script_dir}/analysis.py"
        self.artifact_path = f"{self.result_dir}/artifacts/output.csv"
        self.write(f"tasks/{self.task_folder}/task.md", "# Example task\n")
        self.write(self.input_path, "value\n1\n")
        self.write(self.script_path, "print('historical source')\n")
        self.write(self.artifact_path, "value\n2\n")
        self.config_sha256 = "b" * 64
        self.input_manifest = {**self.identity, "inputs": [
            {"path": self.input_path, "sha256": self.digest(self.input_path),
             "source_path": "profile://example/input/example.csv",
             "availability": "preserved"}]}
        self.script_manifest = {**self.identity, "scripts": [
            {"path": self.script_path, "sha256": self.digest(self.script_path)}]}
        self.record = {
            "task_id": self.task_id, "run_id": self.run_id, "status": "historical_import",
            "started_at": None, "completed_at": None, "code_commit": None,
            "limitations": ["Imported historical evidence; execution times were not recorded."],
            "run_id_date_source": "Task prompt timestamp in profile://example/.sci_history",
            "config_id": "cfg-01", "config_path": None, "config_sha256": self.config_sha256,
            "input_manifest_path": f"{self.run_dir}/input_manifest.json",
            "script_manifest_path": f"{self.run_dir}/script_manifest.json",
            "task_path": f"tasks/{self.task_folder}/task.md", "result_path": self.result_dir}
        self.provenance = {
            "task_id": self.task_id, "run_id": self.run_id, "config_id": "cfg-01",
            "config_sha256": self.config_sha256, "run_path": f"{self.run_dir}/run.json",
            "artifacts": [{"path": "artifacts/output.csv",
                           "sha256": self.digest(self.artifact_path),
                           "original_filename": "Original Output.csv"}]}
        self.migration = {
            "migration_date": "2026-11-28",
            "files": [{"old_path": "results/Old Output.csv", "new_path": self.artifact_path,
                       "sha256": self.digest(self.artifact_path), "kind": "result"}],
            "recovered_files": [], "evaluation_layout_migrations": [], "runs": [],
            "path_sanitization": {"changed_files": []}}
        self.save_all()

    # -- fixture helpers ---------------------------------------------------

    def write(self, relative: str, text: str) -> None:
        target = self.root / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text)

    def dump(self, relative: str, value: Any) -> None:
        self.write(relative, json.dumps(value))

    def digest(self, relative: str) -> str:
        return hashlib.sha256((self.root / relative).read_bytes()).hexdigest()

    def save_all(self) -> None:
        self.dump(f"{self.run_dir}/input_manifest.json", self.input_manifest)
        self.dump(f"{self.run_dir}/script_manifest.json", self.script_manifest)
        self.dump(f"{self.run_dir}/run.json", self.record)
        self.dump(f"{self.result_dir}/provenance.json", self.provenance)
        self.dump("migration_map.json", self.migration)

    def attach_config(self) -> None:
        """Give the run a configuration file, as records of the first migration had."""
        config_path = f"config/tasks/{self.task_id}.json"
        self.dump(config_path, {"config_id": "cfg-01", **self.identity,
                                "config_version": 1, "parameters": {}})
        self.record["config_path"] = config_path
        self.record["config_sha256"] = self.digest(config_path)
        self.provenance["config_sha256"] = self.record["config_sha256"]
        self.dump(f"{self.run_dir}/run.json", self.record)
        self.dump(f"{self.result_dir}/provenance.json", self.provenance)

    def add_second_run(self) -> str:
        """Add a second, valid run of the same task and return its run id."""
        second = "RUN-20261102-001"
        run_dir = f"runs/{self.task_folder}/{second}"
        script_dir = f"scripts/analysis/{self.task_folder}/{second}"
        result_dir = f"results/{self.task_folder}/{second}"
        identity = {"task_id": self.task_id, "run_id": second}
        self.write(f"{run_dir}/input/example.csv", "value\n1\n")
        self.write(f"{script_dir}/analysis.py", "print('historical source')\n")
        self.write(f"{result_dir}/artifacts/output.csv", "value\n2\n")
        own_input = f"{run_dir}/input/example.csv"
        own_script = f"{script_dir}/analysis.py"
        self.dump(f"{run_dir}/input_manifest.json", {**identity, "inputs": [
            {"path": own_input, "sha256": self.digest(own_input),
             "source_path": "profile://example/input/example.csv", "availability": "preserved"}]})
        self.dump(f"{run_dir}/script_manifest.json", {**identity, "scripts": [
            {"path": own_script, "sha256": self.digest(own_script)}]})
        self.dump(f"{run_dir}/run.json", {
            **self.record, "run_id": second,
            "input_manifest_path": f"{run_dir}/input_manifest.json",
            "script_manifest_path": f"{run_dir}/script_manifest.json",
            "result_path": result_dir})
        self.dump(f"{result_dir}/provenance.json",
                  {**self.provenance, "run_id": second, "run_path": f"{run_dir}/run.json"})
        return second

    def validate(self, base_ref: str | None = None) -> dict[str, Any]:
        return module.validate(self.root, base_ref)

    def errors(self) -> str:
        return "\n".join(self.validate()["errors"])

    def git(self, *args: str) -> None:
        subprocess.run(["git", *args], cwd=self.root, check=True, capture_output=True)

    def commit_history(self, with_old_file: bool = True) -> str:
        """Turn the temporary root into a git repository and return its commit id."""
        if shutil.which("git") is None:
            self.skipTest("git is not available")
        if with_old_file:
            self.write("results/Old Output.csv", "value\n2\n")
        self.git("init", "-q")
        self.git(*GIT_IDENTITY, "add", "-A")
        self.git(*GIT_IDENTITY, "commit", "-q", "--no-gpg-sign", "-m", "history")
        if with_old_file:
            (self.root / "results/Old Output.csv").unlink()
        return subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=self.root, text=True).strip()

    # -- a valid archive ---------------------------------------------------

    def test_valid_archive_and_read_only(self):
        before = {str(p): p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        result = self.validate()
        self.assertEqual([], result["errors"])
        self.assertEqual([], result["warnings"])
        self.assertEqual(1, result["counts"]["runs"])
        self.assertEqual(1, result["counts"]["scripts"])
        after = {str(p): p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        self.assertEqual(before, after)

    # -- run record --------------------------------------------------------

    def test_run_folder_identity_mismatch(self):
        self.record["run_id"] = "wrong"
        self.dump(f"{self.run_dir}/run.json", self.record)
        self.assertIn("run_id", self.errors())

    def test_run_id_must_follow_the_dated_convention(self):
        odd_run = f"runs/{self.task_folder}/RUN-20261101-1"
        self.record["run_id"] = "RUN-20261101-1"
        self.dump(f"{odd_run}/run.json", self.record)
        self.assertIn("RUN-YYYYMMDD-NNN", self.errors())

    def test_task_id_must_match_the_task_folder_prefix(self):
        self.record["task_id"] = "TASK-002"
        self.dump(f"{self.run_dir}/run.json", self.record)
        self.assertIn("task folder", self.errors())

    def test_missing_required_field(self):
        self.record.pop("task_id")
        self.dump(f"{self.run_dir}/run.json", self.record)
        self.assertIn("task_id", self.errors())

    def test_unhashable_identity_is_error_not_crash(self):
        self.record["run_id"] = ["invalid"]
        self.dump(f"{self.run_dir}/run.json", self.record)
        self.assertIn("run_id", self.errors())

    def test_wrong_result_folder(self):
        self.record["result_path"] = f"tasks/{self.task_folder}"
        self.dump(f"{self.run_dir}/run.json", self.record)
        self.assertIn("result folder", self.errors())

    def test_wrong_task_folder(self):
        self.record["task_path"] = "README.md"
        self.dump(f"{self.run_dir}/run.json", self.record)
        self.assertIn("task folder", self.errors())

    def test_path_escape(self):
        self.record["task_path"] = "../../outside.md"
        self.dump(f"{self.run_dir}/run.json", self.record)
        self.assertIn("outside", self.errors())

    def test_absolute_path_rejected(self):
        self.record["task_path"] = str(self.root / "README.md")
        self.dump(f"{self.run_dir}/run.json", self.record)
        self.assertIn("relative", self.errors())

    def test_symlink_escape(self):
        (self.root / "external.md").symlink_to("/etc/hostname")
        self.record["task_path"] = "external.md"
        self.dump(f"{self.run_dir}/run.json", self.record)
        self.assertIn("outside", self.errors())

    # -- configuration and unavailable metadata ----------------------------

    def test_null_config_path_needs_a_checksum_and_an_explanation(self):
        for field, value in (("config_sha256", None), ("limitations", [])):
            with self.subTest(field=field):
                original = self.record[field]
                self.record[field] = value
                self.dump(f"{self.run_dir}/run.json", self.record)
                self.assertIn("config_path", self.errors())
                self.record[field] = original
        self.dump(f"{self.run_dir}/run.json", self.record)
        self.assertEqual([], self.validate()["errors"])

    def test_null_execution_fields_need_limitations(self):
        self.attach_config()
        self.record["limitations"] = []
        self.dump(f"{self.run_dir}/run.json", self.record)
        self.assertIn("limitations", self.errors())

    def test_config_file_checksum_mismatch(self):
        self.attach_config()
        self.dump(self.record["config_path"], {"config_id": "cfg-01", **self.identity})
        self.assertIn("checksum", self.errors())

    def test_config_identity_mismatch(self):
        self.attach_config()
        self.record["config_id"] = "wrong"
        self.dump(f"{self.run_dir}/run.json", self.record)
        self.assertIn("config_id", self.errors())

    def test_config_task_mismatch(self):
        self.attach_config()
        self.dump(self.record["config_path"], {"config_id": "cfg-01", "task_id": "wrong",
                                               "config_version": 1})
        self.assertIn("task_id", self.errors())

    def test_configuration_run_id_must_match_run(self):
        self.attach_config()
        self.dump(self.record["config_path"], {"config_id": "cfg-01", "task_id": self.task_id,
                                               "run_id": "other-run", "config_version": 1})
        self.assertIn("configuration run_id mismatch", self.errors())

    # -- manifests ---------------------------------------------------------

    def test_missing_input(self):
        (self.root / self.input_path).unlink()
        self.assertIn("missing", self.errors())

    def test_manifest_identifiers_must_match_run(self):
        for name in ("input_manifest.json", "script_manifest.json"):
            original = json.loads((self.root / self.run_dir / name).read_text())
            for field in ("task_id", "run_id"):
                with self.subTest(manifest=name, field=field):
                    self.dump(f"{self.run_dir}/{name}", {**original, field: "other-run"})
                    self.assertIn(f"manifest {field} mismatch", self.errors())
            self.dump(f"{self.run_dir}/{name}", original)

    def test_malformed_json(self):
        self.write(f"{self.run_dir}/input_manifest.json", "{")
        self.assertIn("JSON", self.errors())

    def test_wrong_json_shape(self):
        self.dump(f"{self.run_dir}/script_manifest.json", [])
        self.assertIn("object", self.errors())

    def test_missing_list_and_bad_entry(self):
        self.dump(f"{self.run_dir}/script_manifest.json", {"scripts": "wrong"})
        self.assertIn("list", self.errors())
        self.dump(f"{self.run_dir}/script_manifest.json", {"scripts": ["wrong"]})
        self.assertIn("object", self.errors())

    def test_invalid_checksum(self):
        self.record["config_sha256"] = "not-a-sha"
        self.dump(f"{self.run_dir}/run.json", self.record)
        self.assertIn("SHA256", self.errors())

    def test_null_input_requires_unavailable_status(self):
        self.dump(f"{self.run_dir}/input_manifest.json", {"inputs": [{"path": None}]})
        self.assertIn("availability=unavailable", self.errors())

    def test_unavailable_input_and_scripts_allowed(self):
        self.dump(f"{self.run_dir}/input_manifest.json", {**self.identity, "inputs": [
            {"path": None, "sha256": None, "source_path": "profile://x/unavailable.csv",
             "availability": "unavailable"}]})
        self.dump(f"{self.run_dir}/script_manifest.json",
                  {**self.identity, "scripts": [], "availability": "unavailable"})
        (self.root / self.input_path).unlink()
        (self.root / self.script_path).unlink()
        result = self.validate()
        self.assertEqual([], result["errors"])
        self.assertEqual(2, len(result["warnings"]))

    def test_empty_script_list_requires_unavailable_status(self):
        self.dump(f"{self.run_dir}/script_manifest.json", {**self.identity, "scripts": []})
        (self.root / self.script_path).unlink()
        self.assertIn("availability", self.errors())

    # -- Run 1 evidence is not a substitute for a missing Run 2 ------------

    def test_script_from_another_run_folder_is_rejected(self):
        other = f"scripts/analysis/{self.task_folder}/RUN-20261102-001/other.py"
        self.write(other, "print('first run')\n")
        self.script_manifest["scripts"][0].update(path=other, sha256=self.digest(other))
        self.dump(f"{self.run_dir}/script_manifest.json", self.script_manifest)
        (self.root / self.script_path).unlink()
        self.assertIn("script folder", self.errors())

    def test_input_outside_the_run_needs_reference_markers(self):
        shared = f"runs/{self.task_folder}/RUN-20261102-001/input/shared.csv"
        self.write(shared, "value\n1\n")
        (self.root / self.input_path).unlink()
        entry = {"path": shared, "sha256": self.digest(shared),
                 "source_path": "profile://example/input/example.csv",
                 "availability": "preserved"}
        self.input_manifest["inputs"] = [entry]
        self.dump(f"{self.run_dir}/input_manifest.json", self.input_manifest)
        self.assertIn("preserved_reference", self.errors())
        # A byte-identical shared input needs only the reference marker and a note.
        referenced = {**entry, "availability": "preserved_reference",
                      "note": "Byte-identical to the preserved input; stored once."}
        self.dump(f"{self.run_dir}/input_manifest.json",
                  {**self.input_manifest, "inputs": [referenced]})
        self.assertEqual([], self.validate()["errors"])
        # A snapshot reference must name a run that is actually recorded.
        snapshot = {**referenced, "source_path": None,
                    "snapshot_reference_run_id": "RUN-20261102-001"}
        self.dump(f"{self.run_dir}/input_manifest.json",
                  {**self.input_manifest, "inputs": [snapshot]})
        self.assertIn("does not name a recorded run", self.errors())
        (self.root / shared).unlink()
        self.add_second_run()
        own = f"runs/{self.task_folder}/RUN-20261102-001/input/example.csv"
        snapshot.update(path=own, sha256=self.digest(own))
        self.dump(f"{self.run_dir}/input_manifest.json",
                  {**self.input_manifest, "inputs": [snapshot]})
        self.assertEqual([], self.validate()["errors"])
        snapshot["snapshot_reference_run_id"] = self.run_id
        self.dump(f"{self.run_dir}/input_manifest.json",
                  {**self.input_manifest, "inputs": [snapshot]})
        self.assertIn("does not lie under", self.errors())

    def test_task_level_input_needs_no_reference_marker(self):
        # A task's agent-facing input lives in the task folder, as task 08's does.
        task_input = f"tasks/{self.task_folder}/input/dataset.h5ad"
        self.write(task_input, "value\n1\n")
        (self.root / self.input_path).unlink()
        self.input_manifest["inputs"] = [{**self.input_manifest["inputs"][0],
                                          "path": task_input, "sha256": self.digest(task_input)}]
        self.dump(f"{self.run_dir}/input_manifest.json", self.input_manifest)
        self.assertEqual([], self.validate()["errors"])

    def test_input_without_source_path_needs_a_note(self):
        self.input_manifest["inputs"][0]["source_path"] = None
        self.dump(f"{self.run_dir}/input_manifest.json", self.input_manifest)
        self.assertIn("requires a note", self.errors())

    def test_unlisted_files_in_run_folders_are_reported(self):
        self.write(f"{self.run_dir}/input/extra.csv", "x\n")
        self.write(f"{self.script_dir}/extra.py", "print('copy of another run')\n")
        self.write(f"{self.result_dir}/artifacts/extra.csv", "x\n")
        errors = self.errors()
        for expected in ("unlisted input file", "unlisted script file", "unlisted result file"):
            self.assertIn(expected, errors)

    # -- provenance and checksums ------------------------------------------

    def test_corrupt_artifact(self):
        self.write(self.artifact_path, "changed")
        self.assertIn("checksum", self.errors())

    def test_provenance_mismatch(self):
        self.provenance["task_id"] = "wrong"
        self.dump(f"{self.result_dir}/provenance.json", self.provenance)
        self.assertIn("task_id", self.errors())

    def test_provenance_configuration_must_match_run(self):
        for field in ("config_id", "config_sha256"):
            with self.subTest(field=field):
                self.dump(f"{self.result_dir}/provenance.json",
                          {**self.provenance, field: "other-config"})
                self.assertIn(f"provenance {field} mismatch", self.errors())

    def test_provenance_missing_original_filename(self):
        self.provenance["artifacts"][0].pop("original_filename")
        self.dump(f"{self.result_dir}/provenance.json", self.provenance)
        self.assertIn("original_filename", self.errors())

    def test_original_checksum_is_kept_but_published_checksum_is_checked(self):
        published = self.digest(self.artifact_path)
        source = "c" * 64
        entry = {**self.migration["files"][0], "sha256": source, "current_sha256": published}
        self.dump("migration_map.json", {**self.migration, "files": [entry]})
        artifact = {**self.provenance["artifacts"][0], "original_sha256": source}
        self.dump(f"{self.result_dir}/provenance.json",
                  {**self.provenance, "artifacts": [artifact]})
        self.assertEqual([], self.validate()["errors"])
        self.dump(f"{self.result_dir}/provenance.json",
                  {**self.provenance, "artifacts": [{**artifact, "original_sha256": "bad"}]})
        self.assertIn("original_sha256 must be", self.errors())
        self.dump(f"{self.result_dir}/provenance.json",
                  {**self.provenance, "artifacts": [
                      {**artifact, "sha256": source, "original_sha256": source}]})
        self.assertIn("checksum mismatch", self.errors())

    def test_provenance_must_use_the_common_field_names(self):
        variant = {key: value for key, value in self.provenance.items()
                   if key not in ("run_path", "config_sha256")}
        variant.update(
            config_hash=self.config_sha256,
            artifacts=[{"relative_path": "artifacts/output.csv",
                        "sha256": self.digest(self.artifact_path),
                        "original_filename": "Original Output.csv"}])
        self.dump(f"{self.result_dir}/provenance.json", variant)
        errors = self.errors()
        self.assertIn("provenance config_sha256 mismatch", errors)
        self.assertEqual(2, errors.count("required relative path is missing"))

    def test_provenance_without_link_to_its_run_is_rejected(self):
        self.provenance.pop("run_path")
        self.dump(f"{self.result_dir}/provenance.json", self.provenance)
        self.assertIn("required relative path is missing", self.errors())

    # -- archive layout ----------------------------------------------------

    def test_no_run_records(self):
        (self.root / self.run_dir / "run.json").unlink()
        self.assertIn("no run records found", self.errors())

    def test_duplicate_run_identity(self):
        other = self.run_dir.replace(self.task_folder, "TASK-002-other")
        self.dump(f"{other}/run.json", self.record)
        self.assertIn("duplicate", self.errors())

    def test_orphan_result(self):
        self.dump("results/orphan/run/provenance.json", self.provenance)
        self.assertIn("orphan", self.errors())

    def test_orphan_script_folder(self):
        self.write(f"scripts/analysis/{self.task_folder}/RUN-20261102-001/stray.py", "pass\n")
        self.assertIn("orphan script folder", self.errors())

    def test_missing_document(self):
        for content in ("  ", ""):
            with self.subTest(content=content):
                self.write("STATUS.md", content)
                self.assertIn("STATUS.md", self.errors())

    def test_binary_document_is_error_not_crash(self):
        (self.root / "STATUS.md").write_bytes(b"\xff")
        self.assertIn("STATUS.md", self.errors())

    def test_invalid_portable_path(self):
        self.write("scripts/bad name.py", "")
        self.assertIn("portable", self.errors())

    def test_task_folder_conventions(self):
        self.write("tasks/TASK-002_Bad/task.md", "# Bad name\n")
        self.write("tasks/TASK-003-empty/task.md", "   \n")
        errors = self.errors()
        self.assertIn("task folder name", errors)
        self.assertIn("task definition", errors)

    # -- syntax, links and host paths --------------------------------------

    def test_malformed_json_anywhere_is_reported(self):
        self.write(f"{self.result_dir}/artifacts/summary.json", "{")
        self.assertIn("cannot parse JSON", self.errors())

    def test_python_syntax_error_anywhere_is_reported(self):
        self.write(f"{self.script_dir}/broken.py", "def (\n")
        self.assertIn("cannot parse Python", self.errors())

    def test_broken_markdown_link_is_reported(self):
        self.write("README.md", "# Title\n\nSee [the missing guide](nope.md).\n")
        self.assertIn("broken link", self.errors())

    def test_external_links_are_not_checked(self):
        self.write("README.md", "# Title\n\n[upstream](https://example.org/x) "
                  "and [section](#title) and [mail](mailto:a@example.org)\n")
        self.assertEqual([], self.validate()["errors"])

    def test_absolute_host_path_in_text_is_reported(self):
        # Assembled at run time so that this test file never contains such a path itself.
        host_path = "/{folder}/alice/data.csv".format(folder="home")
        self.write(self.script_path, f"INPUT = '{host_path}'\n")
        self.script_manifest["scripts"][0]["sha256"] = self.digest(self.script_path)
        self.dump(f"{self.run_dir}/script_manifest.json", self.script_manifest)
        self.assertIn("host-specific path", self.errors())

    # -- migration map -----------------------------------------------------

    def test_migration_map_entries_are_checked(self):
        cases = {
            "files": [{"old_path": "old.csv", "new_path": "results/missing.csv",
                       "sha256": "d" * 64, "kind": "result"}],
            "recovered_files": [{"source_path": "profile://x/y", "current_path": "missing.txt",
                                 "sha256": "d" * 64, "kind": "recovered_historical_file"}],
            "evaluation_layout_migrations": [{"from": "scripts/old.py", "to": "missing.py",
                                              "sha256": "d" * 64}],
            "runs": [{"run_path": "missing/run.json", "result_path": "missing"}],
        }
        for section, entries in cases.items():
            with self.subTest(section=section):
                self.dump("migration_map.json", {**self.migration, section: entries})
                self.assertIn("missing", self.errors())
        self.dump("migration_map.json",
                  {**self.migration, "path_sanitization": {"changed_files": [
                      {"path": "missing.txt"}]}})
        self.assertIn("missing", self.errors())

    def test_migration_map_modified_copy_uses_current_checksum(self):
        entry = {**self.migration["files"][0], "current_sha256": self.digest(self.artifact_path),
                 "sha256": "c" * 64}
        self.dump("migration_map.json", {**self.migration, "files": [entry]})
        self.assertEqual([], self.validate()["errors"])

    def test_missing_migration_map_is_reported(self):
        (self.root / "migration_map.json").unlink()
        self.assertIn("migration_map.json", self.errors())

    def test_record_checksums_must_agree_with_the_migration_map(self):
        entry = {**self.migration["files"][0], "current_sha256": "c" * 64}
        self.dump("migration_map.json", {**self.migration, "files": [entry]})
        self.assertIn("published checksum in migration_map.json", self.errors())
        self.dump("migration_map.json", self.migration)
        artifact = {**self.provenance["artifacts"][0], "original_sha256": "c" * 64}
        self.dump(f"{self.result_dir}/provenance.json",
                  {**self.provenance, "artifacts": [artifact]})
        self.assertIn("source checksum in migration_map.json", self.errors())

    def test_preserved_label_rejects_a_modified_copy(self):
        entry = {**self.migration["files"][0], "kind": "original_file_preserved",
                 "sha256": "c" * 64, "current_sha256": self.digest(self.artifact_path)}
        self.dump("migration_map.json", {**self.migration, "files": [entry]})
        self.assertIn("kind original_file_preserved", self.errors())

    def test_replaced_duplicate_input_is_verified_through_its_reference(self):
        entry = {"source_path": "profile://x/copy.csv", "path": f"{self.run_dir}/input/copy.csv",
                 "sha256": self.digest(self.input_path), "kind": "recovered_input",
                 "replaced_by_reference": self.input_path}
        self.dump("migration_map.json", {**self.migration, "recovered_files": [entry]})
        self.assertEqual([], self.validate()["errors"])
        self.write(f"{self.run_dir}/input/copy.csv", "different\n")
        entry["replaced_by_reference"] = f"{self.run_dir}/input/copy.csv"
        self.dump("migration_map.json", {**self.migration, "recovered_files": [entry]})
        self.assertIn("reference", self.errors())

    def test_source_checksums_are_verified_against_the_base_commit(self):
        commit = self.commit_history()
        self.dump("migration_map.json", {**self.migration, "base_commit": commit})
        result = self.validate()
        self.assertEqual([], result["errors"])
        self.assertEqual([], result["warnings"])
        self.assertEqual(1, result["counts"]["base_verified"])

    def test_source_checksum_mismatch_at_base_commit_is_reported(self):
        commit = self.commit_history()
        entry = {**self.migration["files"][0], "current_sha256": self.digest(self.artifact_path),
                 "sha256": "c" * 64}
        self.dump("migration_map.json", {**self.migration, "base_commit": commit,
                                         "files": [entry]})
        self.assertIn("source checksum mismatch", self.errors())

    def test_source_missing_from_base_commit_is_a_warning(self):
        commit = self.commit_history(with_old_file=False)
        self.dump("migration_map.json", {**self.migration, "base_commit": commit})
        result = self.validate()
        self.assertEqual([], result["errors"])
        self.assertEqual(1, result["counts"]["base_not_found"])
        self.assertTrue(any("not found at base ref" in w for w in result["warnings"]))

    def test_unavailable_base_commit_is_a_warning_not_an_error(self):
        self.dump("migration_map.json", {**self.migration, "base_commit": "0" * 40})
        result = self.validate()
        self.assertEqual([], result["errors"])
        self.assertTrue(any("not verified" in w for w in result["warnings"]))
        self.assertEqual(0, result["counts"]["base_verified"])

    def test_base_ref_option_overrides_the_map(self):
        commit = self.commit_history()
        result = self.validate(base_ref=commit[:7])
        self.assertEqual(1, result["counts"]["base_verified"])
        rejected = self.validate(base_ref="--help")
        self.assertEqual([], rejected["errors"])
        self.assertTrue(any("base ref" in w for w in rejected["warnings"]))

    # -- command line ------------------------------------------------------

    def test_cli_success_and_failure(self):
        command = [sys.executable, "-B", str(MODULE_PATH), "--root", str(self.root)]
        completed = subprocess.run([*command, "--json"], capture_output=True, text=True)
        self.assertEqual(0, completed.returncode, completed.stderr)
        self.assertEqual([], json.loads(completed.stdout)["errors"])
        passed = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(0, passed.returncode, passed.stderr)
        self.assertIn("no scientific rerun", passed.stdout)
        self.write("STATUS.md", "")
        completed = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(1, completed.returncode)
        self.assertIn("STATUS.md", completed.stdout)
        self.assertIn("FAIL", completed.stdout)

    def test_missing_root_is_an_error_not_a_crash(self):
        completed = subprocess.run(
            [sys.executable, "-B", str(MODULE_PATH), "--root", str(self.root / "absent")],
            capture_output=True, text=True)
        self.assertEqual(1, completed.returncode, completed.stderr)
        self.assertIn("not found", completed.stdout)


if __name__ == "__main__":
    unittest.main()
