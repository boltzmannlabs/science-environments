"""Strict validator for all 5 enzyme environments against root README.md and CONTRIBUTING.md."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, ValidationError

ENVS = (
    "enzyme-variant-optimization",
    "Denovo-Enzyme-Design",
    "enzyme-directed-evolution",
    "enzyme-function-and-retrosynthesis",
    "enzyme-cascade-and-pathways",
)
INVALID_WIN_CHARS = re.compile(r'[<>:"/\\|?*]')
LOCAL_PATH_RE = re.compile(r"(?:/home/|/Users/|extractions/)")
SCI_EXTS = {".csv", ".tsv", ".fasta", ".fa", ".pdb", ".cif", ".npz", ".png", ".jpg", ".jpeg", ".svg"}
TASK_DIR_RE = re.compile(r"^TASK-[0-9]{3}-[a-z0-9-]+$")
TASK_ID_RE = re.compile(r"^TASK-[0-9]{3}$")
COMP_RE = re.compile(r"^[a-z0-9.+-]+$")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _validate_normalized_artifact(res_dir: Path, art: dict) -> None:
    rel = art["path"]
    if not rel.startswith("artifacts/"):
        raise ValueError(f"Scientific artifact must reside under artifacts/: {res_dir / rel}")
    fname = Path(rel).name
    fields = art.get("filename_components")
    if not isinstance(fields, dict):
        raise ValueError(f"Missing filename_components metadata for {res_dir / rel}")
    expected_keys = {"artifact_id", "tool_name", "timestamp_utc", "run_reference", "model_identifier", "parameters"}
    if set(fields.keys()) != expected_keys:
        raise ValueError(f"Invalid filename_components keys for {res_dir / rel}")
    if not art.get("original_filename"):
        raise ValueError(f"Missing original_filename for {res_dir / rel}")
    for k in expected_keys - {"timestamp_utc"}:
        if not isinstance(fields[k], str) or not COMP_RE.fullmatch(fields[k]):
            raise ValueError(f"Invalid filename component {k}={fields[k]!r} in {res_dir / rel}")
    ts = fields["timestamp_utc"] or "unreported"
    if ts != "unreported" and not re.fullmatch(r"[0-9]{8}T[0-9]{6}Z", ts):
        raise ValueError(f"Invalid UTC timestamp {ts!r} in {res_dir / rel}")
    expected_name = "_".join([
        fields["artifact_id"],
        fields["tool_name"],
        ts,
        fields["run_reference"],
        fields["model_identifier"],
        fields["parameters"],
    ]) + Path(rel).suffix
    if fname != expected_name:
        raise ValueError(f"Artifact filename {fname!r} != expected {expected_name!r}")


def validate_wave1_records(repo_root: Path) -> dict:
    repo_root = repo_root.resolve()
    schema_path = repo_root / "scripts/enzyme_eval/evaluation.schema.json"
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    ev_validator = Draft202012Validator(schema)

    total_tasks = 0
    total_benchmarks = 0
    total_runs = 0
    total_artifacts = 0
    total_norm_artifacts = 0
    total_links = 0

    for env_id in ENVS:
        env_dir = repo_root / "environments" / env_id

        # 1. Validate all new tasks (strict TASK-XXX-<kebab-slug>, standard ## Metadata, benchmark.yaml, benchmark_registry.json)
        bm_reg_path = env_dir / "benchmark/benchmark_registry.json"
        if not bm_reg_path.is_file():
            raise ValueError(f"Missing benchmark_registry.json: {bm_reg_path}")
        bm_reg = json.loads(bm_reg_path.read_text(encoding="utf-8"))
        for bm in bm_reg.get("benchmarks", []):
            tid = bm["task_id"]
            tdir = bm["task_dir"]
            if not TASK_ID_RE.fullmatch(tid) or not TASK_DIR_RE.fullmatch(tdir) or not tdir.startswith(tid + "-"):
                raise ValueError(f"Non-conforming task naming in {env_id}: {tid} / {tdir}")
            tmd = env_dir / "tasks" / tdir / "task.md"
            tmd_text = tmd.read_text(encoding="utf-8")
            if "## Metadata" not in tmd_text or "an appropriate computational tool" in tmd_text:
                raise ValueError(f"Non-conforming task.md content in {tmd}")
            bm_yaml = env_dir / "benchmark" / bm["definition"]
            if not bm_yaml.is_file():
                raise ValueError(f"Missing benchmark.yaml: {bm_yaml}")
            yaml.safe_load(bm_yaml.read_text(encoding="utf-8"))
            ref_doc = env_dir / "benchmark" / bm["reference_data"]
            if not ref_doc.is_file():
                raise ValueError(f"Missing benchmark reference_data file: {ref_doc}")
            for md_doc in (
                env_dir / "benchmark/definitions" / tid / "README.md",
                env_dir / "config/tasks" / tid / "README.md",
            ):
                if md_doc.is_file():
                    for lnk in re.findall(r"\[[^\]]+\]\(([^)#\s]+(?:/[^)#\s]+|\.(?:md|json|yaml|yml|csv|py)))(?:#[^)]+)?\)", md_doc.read_text(encoding="utf-8")):
                        if lnk.startswith(("http://", "https://")):
                            continue
                        tgt = (md_doc.parent / lnk).resolve()
                        if not tgt.is_relative_to(repo_root) or not tgt.exists():
                            raise ValueError(f"Broken link in {md_doc}: {lnk}")
                        total_links += 1
            total_tasks += 1
            total_benchmarks += 1

        # Check index READMEs for broken links
        for idx_doc in (env_dir / "tasks/README.md", env_dir / "config/tasks/README.md"):
            if idx_doc.is_file():
                for lnk in re.findall(r"\[[^\]]+\]\(([^)#\s]+(?:/[^)#\s]+|\.(?:md|json|yaml|yml|csv|py)))(?:#[^)]+)?\)", idx_doc.read_text(encoding="utf-8")):
                    if lnk.startswith(("http://", "https://")):
                        continue
                    tgt = (idx_doc.parent / lnk).resolve()
                    if not tgt.is_relative_to(repo_root) or not tgt.exists():
                        raise ValueError(f"Broken link in {idx_doc}: {lnk}")
                    total_links += 1

        # 2. Validate Wave-1 registry, evaluation index, runs, results, and 6-component artifacts
        reg_name = "wave1_registry.json" if env_id == "enzyme-variant-optimization" else "registry.json"
        idx_name = "WAVE1_EVALUATION_INDEX.md" if env_id == "enzyme-variant-optimization" else "EVALUATION_INDEX.md"

        reg_path = env_dir / "runs" / reg_name
        idx_path = env_dir / "results" / idx_name
        if not reg_path.is_file() or not idx_path.is_file():
            raise ValueError(f"Missing Wave-1 registry or index in {env_id}")

        reg = json.loads(reg_path.read_text(encoding="utf-8"))
        idx_text = idx_path.read_text(encoding="utf-8")

        for link in re.findall(r"\]\(([^)#]+)(?:#[^)]+)?\)", idx_text):
            if link.startswith(("http://", "https://")):
                continue
            target = (idx_path.parent / link).resolve()
            if not target.is_relative_to(repo_root) or not target.exists():
                raise ValueError(f"Broken or escaping link in {idx_path}: {link}")
            total_links += 1

        seen = set()
        for entry in reg.get("runs", []):
            task_id = entry["task_id"]
            run_id = entry["run_id"]
            if not TASK_ID_RE.fullmatch(task_id):
                raise ValueError(f"Wave-1 run must use stable TASK-XXX folder, got {task_id!r} in {env_id}")
            key = (task_id, run_id)
            if key in seen:
                raise ValueError(f"Duplicate run in {reg_path}: {key}")
            seen.add(key)
            if task_id not in idx_text or run_id not in idx_text:
                raise ValueError(f"Index {idx_path} missing {task_id} / {run_id}")

            run_dir = env_dir / "runs" / task_id / run_id
            res_dir = env_dir / "results" / task_id / run_id
            run_json = json.loads((run_dir / "run.json").read_text(encoding="utf-8"))
            prov_json = json.loads((res_dir / "provenance.json").read_text(encoding="utf-8"))
            eval_json = json.loads((res_dir / "evaluation.json").read_text(encoding="utf-8"))

            for label, rec in (("run.json", run_json), ("provenance.json", prov_json), ("evaluation.json", eval_json)):
                if rec.get("task_id") != task_id or rec.get("run_id") != run_id:
                    raise ValueError(f"Identity mismatch in {env_id}/{task_id}/{run_id}/{label}")

            try:
                ev_validator.validate(eval_json)
            except ValidationError as exc:
                raise ValueError(f"Schema error in {res_dir / 'evaluation.json'}: {exc.message}") from exc
            for st in ("hypothesis_generation", "workflow_planning", "workflow_execution", "outcome"):
                so = eval_json[st]
                if set(so.keys()) != {"classification", "regression"}:
                    raise ValueError(f"Unexpected keys in {st} of {res_dir / 'evaluation.json'}")
                if so["classification"] is not None and type(so["classification"]) is not int:
                    raise ValueError(f"Boolean/non-int classification in {res_dir / 'evaluation.json'}")
                if so["regression"] is not None and type(so["regression"]) not in (int, float):
                    raise ValueError(f"Boolean/non-numeric regression in {res_dir / 'evaluation.json'}")

            backlink = (res_dir / prov_json["run_record"]).resolve()
            if backlink != (run_dir / "run.json").resolve():
                raise ValueError(f"Broken provenance run_record backlink in {res_dir}")

            listed = set()
            for art in prov_json.get("artifacts", []):
                fpath = (res_dir / art["path"]).resolve()
                if not fpath.is_relative_to(res_dir.resolve()) or not fpath.is_file():
                    raise ValueError(f"Invalid artifact path in {res_dir}: {art['path']}")
                if sha256_file(fpath) != art["sha256"]:
                    raise ValueError(f"SHA-256 mismatch in {res_dir}: {art['path']}")
                if fpath.suffix.lower() in SCI_EXTS:
                    _validate_normalized_artifact(res_dir, art)
                    total_norm_artifacts += 1
                listed.add(art["path"])
                total_artifacts += 1
            actual = {p.relative_to(res_dir).as_posix() for p in res_dir.rglob("*") if p.is_file() and p.name != "provenance.json"}
            if listed != actual or len(listed) != len(prov_json.get("artifacts", [])):
                raise ValueError(f"Provenance inventory mismatch in {res_dir}")

            for md in ("REPORT.md", "evaluation_report.md"):
                p = res_dir / md
                if p.is_file() and LOCAL_PATH_RE.search(p.read_text(encoding="utf-8", errors="replace")):
                    raise ValueError(f"Local filesystem path leaked into {p}")

            total_runs += 1

    # 3. Portable Windows path check + zero hardcoded /home/ or /Users/ paths in scripts/enzyme_eval/*.py
    for pyf in (repo_root / "scripts/enzyme_eval").glob("*.py"):
        if pyf.name != "validate_wave1_records.py" and LOCAL_PATH_RE.search(pyf.read_text(encoding="utf-8")):
            raise ValueError(f"Hardcoded local filesystem path in {pyf}")
    for root in [repo_root / "environments" / e for e in ENVS] + [repo_root / "scripts/enzyme_eval"]:
        for path in root.rglob("*"):
            rel_parts = path.relative_to(repo_root).parts
            if any(INVALID_WIN_CHARS.search(part) or " " in part for part in rel_parts):
                raise ValueError(f"Non-portable path component: {path.relative_to(repo_root)}")

    return {
        "environments_validated": len(ENVS),
        "new_tasks_validated": total_tasks,
        "benchmarks_validated": total_benchmarks,
        "wave1_runs_validated": total_runs,
        "wave1_artifacts_verified": total_artifacts,
        "normalized_scientific_artifacts_verified": total_norm_artifacts,
        "index_links_verified": total_links,
        "portable_paths_validated": True,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[2])
    args = parser.parse_args()
    print(json.dumps(validate_wave1_records(args.repo_root), indent=2))


if __name__ == "__main__":
    main()
