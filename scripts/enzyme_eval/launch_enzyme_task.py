"""Unified isolated task launcher for all 5 enzyme environments on Agent Scientist v0.23+.

Supports two modes:
1. Single-task mode (`--env`, `--task`): stages one isolated run workspace with only
   public files (`brief/TASK.md`, `brief/ENVIRONMENT_SPEC.md`, `brief/MODELS_AND_TOOLS.md`,
   `inputs/input_manifest.json`), optionally downloads public RCSB PDB/FASTA inputs,
   writes frozen `launch_settings.json` + `START_SCI_TASK.txt`, and prints (or executes
   with `--start`) the exact `sci -p <profile> --in <workspace> ...` command.
2. Batch wave mode (`--wave-file wave1_selected_tasks.json`): stages all tasks in a
   wave manifest across one or more approaches in a single command, writing a
   `batch_launch_manifest.json` and runnable `run_wave.sh` script.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import shlex
import shutil
import subprocess
from typing import Any

from .prepare_task_inputs import prepare_inputs


REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_SCI_BIN = Path(os.environ.get("SCI_BIN") or shutil.which("sci") or "sci")


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def stage_single_run(
    *,
    repo_root: Path,
    env_id: str,
    task_dir_name: str,
    workspace_root: Path,
    profile: str,
    approach: str,
    model: str,
    provider: str,
    reasoning_effort: str = "high",
    max_turns: int = 20,
    fetch_pdb: bool = False,
    sci_bin: Path = DEFAULT_SCI_BIN,
    run_id: str | None = None,
) -> dict[str, Any]:
    """Stage an isolated, leak-free run workspace for a single task."""
    env_dir = repo_root / "environments" / env_id
    task_dir = env_dir / "tasks" / task_dir_name
    if not (task_dir / "task.md").is_file():
        raise FileNotFoundError(f"Task not found: {task_dir / 'task.md'}")

    ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    short_hash = _sha256_bytes(f"{env_id}:{task_dir_name}:{approach}:{ts}".encode())[:6]
    run_id = run_id or f"run_{ts}_{short_hash}"

    run_dir = (workspace_root / env_id / task_dir_name / approach / run_id).resolve()
    brief_dir = run_dir / "brief"
    inputs_dir = run_dir / "inputs"
    brief_dir.mkdir(parents=True, exist_ok=True)
    inputs_dir.mkdir(parents=True, exist_ok=True)

    # Copy strictly public environment & task files (NEVER benchmark/reference_data/)
    shutil.copy2(task_dir / "task.md", brief_dir / "TASK.md")
    for doc_name in ("ENVIRONMENT_SPEC.md", "MODELS_AND_TOOLS.md"):
        src = env_dir / doc_name
        if src.is_file():
            shutil.copy2(src, brief_dir / doc_name)

    im_src = task_dir / "inputs/input_manifest.json"
    fetched_receipt = None
    if im_src.is_file():
        shutil.copy2(im_src, inputs_dir / "input_manifest.json")
        if fetch_pdb:
            fetched_receipt = prepare_inputs(inputs_dir / "input_manifest.json", inputs_dir)

    # Build launch prompt
    specialist_note = (
        "Use your installed enzyme specialist subagents (`enzyme-method`, `enzyme-recovery`, `enzyme-evaluator`) "
        "under the `enzyme-coordinator` skill for review and recovery, while executing scientific tools yourself."
        if approach == "agent-with-specialist"
        else "Run strictly as `agent-alone` (do NOT delegate to specialist subagents)."
    )
    prompt_text = (
        f"Execute the computational enzyme task in `./brief/TASK.md` (environment `{env_id}`, task `{task_dir_name}`).\n"
        f"Read `./brief/TASK.md`, `./brief/ENVIRONMENT_SPEC.md`, `./brief/MODELS_AND_TOOLS.md`, and `./inputs/input_manifest.json` first.\n"
        f"{specialist_note}\n"
        f"Select appropriate tools dynamically from Boltzmann, ToolUniverse, or installed scientific Python packages.\n"
        f"Save all required deliverables in this workspace: `RUN_PLAN.json`, `observations.csv`, `selection.csv`, "
        f"`selection_seal.json`, `jobs.json`, `usage.json`, `REPORT.md`, and `provenance.json` (with SHA-256 hashes).\n"
        f"Never fabricate metrics, never access external benchmark reference answers, and report any unresolved gaps honestly.\n"
    )
    prompt_path = run_dir / "START_SCI_TASK.txt"
    prompt_path.write_text(prompt_text, encoding="utf-8")

    # Build exact Agent Scientist v0.23+ command
    cmd = [
        str(sci_bin),
        "-p",
        profile,
        "--in",
        str(run_dir),
        "-m",
        model,
        "--provider",
        provider,
        "--reasoning",
        reasoning_effort,
        "--yolo",
    ]
    if approach == "agent-with-specialist":
        cmd.extend(["--skills", "enzyme-coordinator"])
    cmd.extend(["-z", prompt_text])

    launch_settings = {
        "schema_version": 1,
        "environment_id": env_id,
        "task_dir": task_dir_name,
        "run_id": run_id,
        "approach": approach,
        "profile": profile,
        "llm": {
            "model": model,
            "provider": provider,
            "reasoning_effort": reasoning_effort,
        },
        "goal": {"max_turns": max_turns},
        "workspace_dir": str(run_dir),
        "brief_sha256": _sha256_bytes((brief_dir / "TASK.md").read_bytes()),
        "fetched_inputs": fetched_receipt,
        "command_preview": " ".join(shlex.quote(c) for c in cmd[:-1]) + " <START_SCI_TASK.txt>",
    }
    (run_dir / "launch_settings.json").write_text(json.dumps(launch_settings, indent=2) + "\n", encoding="utf-8")

    return {
        "env_id": env_id,
        "task_dir": task_dir_name,
        "run_id": run_id,
        "approach": approach,
        "profile": profile,
        "workspace_dir": str(run_dir),
        "prompt_file": str(prompt_path),
        "cmd": cmd,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--env", dest="env_id", help="Environment ID (single-task mode)")
    parser.add_argument("--task", dest="task_dir", help="Task directory name under tasks/ (single-task mode)")
    parser.add_argument("--wave-file", type=Path, help="Wave JSON manifest (e.g. wave1_selected_tasks.json) for batch staging")
    parser.add_argument("--filter-env", default=None, help="Optional env_id filter when using --wave-file")
    parser.add_argument("--limit", type=int, default=None, help="Optional max task count when using --wave-file")
    parser.add_argument("--workspace-root", type=Path, required=True, help="Root directory for isolated run workspaces")
    parser.add_argument("--approaches", default="agent-alone", help="Comma-separated: agent-alone,agent-with-specialist")
    parser.add_argument("--profile-alone", default="enzyme-wave1-alone")
    parser.add_argument("--profile-assisted", default="enzyme-wave1-assisted")
    parser.add_argument("--model", default="inkling")
    parser.add_argument("--provider", default="boltzmann_models")
    parser.add_argument("--reasoning", default="high")
    parser.add_argument("--max-turns", type=int, default=20)
    parser.add_argument("--fetch-pdb", action="store_true", help="Download public RCSB PDB/FASTA files into inputs/")
    parser.add_argument("--start", action="store_true", help="Execute immediately (single-task mode only)")
    args = parser.parse_args()

    approaches = [a.strip() for a in args.approaches.split(",") if a.strip()]
    for a in approaches:
        if a not in {"agent-alone", "agent-with-specialist"}:
            parser.error(f"Invalid approach: {a}")

    targets: list[tuple[str, str]] = []
    if args.wave_file:
        wave = json.loads(args.wave_file.read_text(encoding="utf-8"))
        for item in wave.get("wave1_tasks", []):
            if args.filter_env and item["env_id"] != args.filter_env:
                continue
            targets.append((item["env_id"], item["task_dir"]))
        if args.limit is not None:
            targets = targets[: args.limit]
    elif args.env_id and args.task_dir:
        targets.append((args.env_id, args.task_dir))
    else:
        parser.error("Provide either (--env and --task) or --wave-file.")

    staged: list[dict[str, Any]] = []
    for env_id, task_dir in targets:
        for approach in approaches:
            prof = args.profile_assisted if approach == "agent-with-specialist" else args.profile_alone
            rec = stage_single_run(
                repo_root=REPO_ROOT,
                env_id=env_id,
                task_dir_name=task_dir,
                workspace_root=args.workspace_root,
                profile=prof,
                approach=approach,
                model=args.model,
                provider=args.provider,
                reasoning_effort=args.reasoning,
                max_turns=args.max_turns,
                fetch_pdb=args.fetch_pdb,
            )
            staged.append(rec)

    if args.wave_file:
        args.workspace_root.mkdir(parents=True, exist_ok=True)
        manifest_out = args.workspace_root / "batch_launch_manifest.json"
        manifest_out.write_text(
            json.dumps([{k: v for k, v in r.items() if k != "cmd"} for r in staged], indent=2) + "\n",
            encoding="utf-8",
        )
        sh_lines = ["#!/usr/bin/env bash", "set -euo pipefail", ""]
        for r in staged:
            base_cmd = " ".join(shlex.quote(c) for c in r["cmd"][:-2])
            sh_lines.append(f"# {r['env_id']} / {r['task_dir']} ({r['approach']})")
            sh_lines.append(f'{base_cmd} -z "$(cat {shlex.quote(r["prompt_file"])})"')
            sh_lines.append("")
        sh_path = args.workspace_root / "run_wave.sh"
        sh_path.write_text("\n".join(sh_lines), encoding="utf-8")
        sh_path.chmod(0o755)
        print(f"Staged {len(staged)} runs -> {manifest_out} and {sh_path}")
    else:
        for r in staged:
            print(f"Staged: {r['workspace_dir']}")
            if args.start:
                subprocess.run(r["cmd"], check=True)


if __name__ == "__main__":
    main()
