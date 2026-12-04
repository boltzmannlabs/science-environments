import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest

from science_envs.cli import main, read_json
from science_envs.contracts import ValidationError


class CliTests(unittest.TestCase):
    def invoke(self, args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = main(args)
        return code, out.getvalue(), err.getvalue()

    def test_full_reference_run_audit_export(self):
        with tempfile.TemporaryDirectory() as tmp:
            record_path = Path(tmp, "run.json")
            catalog_path = Path(tmp, "catalog.json")
            output = Path(tmp, "sft.jsonl")
            code, _, err = self.invoke(["demo", "--seed", "42", "--reference",
                                       "--output", str(record_path)])
            self.assertEqual((code, err), (0, ""))
            record = read_json(str(record_path))
            catalog_path.write_text(json.dumps([record["manifest"]]))
            code, text, _ = self.invoke(["audit-splits", str(catalog_path)])
            self.assertEqual(code, 0)
            self.assertTrue(json.loads(text)["passed"])
            code, _, err = self.invoke(["export-sft", str(record_path), "--catalog",
                                       str(catalog_path), "--output", str(output)])
            self.assertEqual((code, err), (0, ""))
            self.assertEqual(len(output.read_text().splitlines()), 1)
            code, _, _ = self.invoke(["demo", "--seed", "42", "--reference",
                                      "--output", str(record_path)])
            self.assertEqual(code, 2)  # Never overwrite an existing run record.

    def test_missing_policy_and_bad_seed_fail_cleanly(self):
        for args in (["demo", "--seed", "-1", "--reference"],
                     ["demo", "--seed", "1", "--submission", "unused.json"],
                     ["demo", "--seed", "1", "--reference", "--policy-id", "fake"]):
            with self.subTest(args=args):
                code, _, err = self.invoke(args)
                self.assertEqual(code, 2)
                self.assertIn("science-envs:", err)

    def test_strict_json_rejects_ambiguous_or_nonfinite_values(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp, "input.json")
            for text in ('{"x": 1, "x": 2}', '{"x": NaN}', '{"x": Infinity}', '{"x": 1e309}'):
                path.write_text(text)
                with self.subTest(text=text), self.assertRaises(ValidationError):
                    read_json(str(path))

    def test_audit_failures_have_nonzero_exit(self):
        with tempfile.TemporaryDirectory() as tmp:
            code, text, _ = self.invoke(["demo", "--seed", "42", "--reference"])
            manifest = json.loads(text)["manifest"]
            other = dict(manifest, split="test")
            path = Path(tmp, "catalog.json")
            path.write_text(json.dumps([manifest, other]))
            code, text, err = self.invoke(["audit-splits", str(path)])
            self.assertEqual((code, err), (1, ""))
            self.assertFalse(json.loads(text)["passed"])
            path.write_text('[]')
            self.assertEqual(self.invoke(["audit-splits", str(path)])[0], 2)


if __name__ == "__main__":
    unittest.main()
