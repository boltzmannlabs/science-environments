"""Validate all Wave-1 run records, result provenance, evaluation schemas, index links, and portable filenames."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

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


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def validate_wave1_records(repo_root: Path) -> dict:
    repo_root = repo_root.resolve()
    schema_path = repo_root / "scripts/enzyme_eval/evaluation.schema.json"
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    ev_validator = Draft202012Validator(schema)

    total_runs = 0
    total_artifacts = 0
    total_links = 0

    for env_id in ENVS:
        env_dir = repo_root / "environments" / env_id
        reg_name = "wave1_registry.json" if env_id == "enzyme-variant-optimization" else "registry.json"
        idx_name = "WAVE1_EVALUATION_INDEX.md" if env_id == "enzyme-variant-optimization" else "EVALUATION_INDEX.md"

        reg_path = env_dir / "runs" / reg_name
        idx_path = env_dir / "results" / idx_name
        if not reg_path.is_file():
            raise ValueError(f"Missing Wave-1 registry: {reg_path}")
        if not idx_path.is_file():
            raise ValueError(f"Missing Wave-1 evaluation index: {idx_path}")

        reg = json.loads(reg_path.read_text(encoding="utf-8"))
        idx_text = idx_path.read_text(encoding="utf-8")

        # Validate every markdown link in index resolves inside repo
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

            # 4-way exact identity consistency
            for label, rec in (("run.json", run_json), ("provenance.json", prov_json), ("evaluation.json", eval_json)):
                if rec.get("task_id") != task_id or rec.get("run_id") != run_id:
                    raise ValueError(f"Identity mismatch in {env_id}/{task_id}/{run_id}/{label}")

            # Validate evaluation.json against JSON Schema (allows independent null, rejects booleans/sub-scores)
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

            # Backlink check
            backlink = (res_dir / prov_json["run_record"]).resolve()
            if backlink != (run_dir / "run.json").resolve():
                raise ValueError(f"Broken provenance run_record backlink in {res_dir}")

            # Artifact inventory + SHA-256 verification
            listed = set()
            for art in prov_json.get("artifacts", []):
                fpath = (res_dir / art["path"]).resolve()
                if not fpath.is_relative_to(res_dir.resolve()) or not fpath.is_file():
                    raise ValueError(f"Invalid artifact path in {res_dir}: {art['path']}")
                if sha256_file(fpath) != art["sha256"]:
                    raise ValueError(f"SHA-256 mismatch in {res_dir}: {art['path']}")
                listed.add(art["path"])
                total_artifacts += 1
            actual = {p.relative_to(res_dir).as_posix() for p in res_dir.rglob("*") if p.is_file() and p.name != "provenance.json"}
            if listed != actual or len(listed) != len(prov_json.get("artifacts", [])):
                raise ValueError(f"Provenance inventory mismatch in {res_dir}")

            # Zero local paths in reports
            for md in ("REPORT.md", "evaluation_report.md"):
                p = res_dir / md
                if p.is_file() and LOCAL_PATH_RE.search(p.read_text(encoding="utf-8", errors="replace")):
                    raise ValueError(f"Local filesystem path leaked into {p}")

            total_runs += 1

    # Windows-compatible path check across all 5 enzyme environments and scripts/enzyme_eval/
    check_roots = [repo_root / "environments" / e for e in ENVS] + [repo_root / "scripts/enzyme_eval"]
    for root in check_roots:
        for path in root.rglob("*"):
            rel_parts = path.relative_to(repo_root).parts
            if any(INVALID_WIN_CHARS.search(part) or " " in part for part in rel_parts):
                raise ValueError(f"Non-portable path component: {path.relative_to(repo_root)}")

    return {
        "environments_validated": len(ENVS),
        "wave1_runs_validated": total_runs,
        "wave1_artifacts_verified": total_artifacts,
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
