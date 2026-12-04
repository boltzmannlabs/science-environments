"""Local CLI; no model credentials, network access or scientific services."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

from .calibration import make_task, reference_solution
from .contracts import TaskManifest, ValidationError, canonical_sha256
from .episodes import export_sft, record_episode
from .partitions import audit_partitions


def _pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValidationError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def _reject_constant(value):
    raise ValidationError(f"invalid JSON numeric constant: {value}")


def read_json(path: str):
    data = json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=_pairs,
                      parse_constant=_reject_constant)
    canonical_sha256(data)  # Also catches exponent overflow (for example 1e309).
    return data


def _catalog(path: str) -> list[TaskManifest]:
    data = read_json(path)
    if not isinstance(data, list) or not data:
        raise ValidationError("catalog must be a nonempty JSON array of task manifests")
    return [TaskManifest.from_dict(item) for item in data]


def _write(text: str, path: str | None) -> None:
    if path is None:
        print(text)
    else:
        # Preserve prior evidence: an explicit existing destination is an error.
        with Path(path).open("x", encoding="utf-8") as stream:
            stream.write(text + "\n")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    demo = commands.add_parser("demo", help="run the public calibration fixture")
    demo.add_argument("--seed", required=True, type=int)
    demo.add_argument("--split", choices=("train", "dev", "test", "audit"), default="train")
    producer = demo.add_mutually_exclusive_group(required=True)
    producer.add_argument("--reference", action="store_true", help="use the analytical reference solver")
    producer.add_argument("--submission", help="JSON file containing slope and intercept")
    demo.add_argument("--policy-id", help="required for an external submission")
    demo.add_argument("--output")
    audit = commands.add_parser("audit-splits", help="check a full manifest catalog")
    audit.add_argument("catalog")
    export = commands.add_parser("export-sft", help="reverify and export fixture train records")
    export.add_argument("records", nargs="+")
    export.add_argument("--catalog", required=True, help="trusted manifest catalog for all partitions")
    export.add_argument("--output")
    args = parser.parse_args(argv)
    try:
        if args.command == "demo":
            _, observation = make_task(args.seed, args.split)
            if args.reference:
                if args.policy_id is not None:
                    raise ValidationError("reference solver identity is fixed; omit --policy-id")
                submission = reference_solution(observation)
                policy_id, policy_kind = "analytic-ols-v1", "reference"
            else:
                if not args.policy_id:
                    raise ValidationError("--policy-id is required with --submission")
                submission = read_json(args.submission)
                policy_id, policy_kind = args.policy_id, "external_submission"
            record = record_episode(args.seed, args.split, submission,
                                    policy_id=policy_id, policy_kind=policy_kind)
            _write(json.dumps(record, indent=2, allow_nan=False), args.output)
        elif args.command == "audit-splits":
            findings = audit_partitions(_catalog(args.catalog))
            print(json.dumps({"passed": not findings, "findings": findings}, indent=2))
            return 1 if findings else 0
        else:
            rows = export_sft([read_json(path) for path in args.records], _catalog(args.catalog))
            _write("\n".join(json.dumps(row, allow_nan=False) for row in rows), args.output)
        return 0
    except (OSError, ValueError, RecursionError) as exc:
        print(f"science-envs: {exc}", file=sys.stderr)
        return 2
