#!/usr/bin/env python3
"""Validate the published hit-identification runs and their pinned evidence."""

import argparse
import ast
from collections import Counter, defaultdict
import csv
from datetime import datetime
from functools import lru_cache
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit
from zipfile import BadZipFile, ZipFile

import yaml


ENV = Path(__file__).resolve().parents[1]
ROOT = ENV.parents[1]
PIN = re.compile(
    r"https://github\.com/boltzmannlabs/science-environments/(blob|tree)/"
    r"([a-f0-9]{40})/([^\s)#?]+)"
)
MARKDOWN_LINK = re.compile(r"\]\(([^\s)]+)\)")
SHA256 = re.compile(r"[a-f0-9]{64}")
MISSING_FIELDS = (
    "started_at", "completed_at", "code_commit", "resolved_config_snapshot",
    "resolved_config_sha256", "backend_runtime_settings", "worker_logs",
)
COVERAGE_COLUMNS = (
    "entry_id", "role", "csv_rows", "successful_score_rows", "pose_exported", "status", "failure_reason"
)
MPRO_CONTROLS = {"remdesivir", "ritonavir"}


class ValidationError(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise ValidationError(message)


def git(*args, input=None):
    return subprocess.check_output(["git", "-C", ROOT, *args], input=input)


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def checked_file(path, expected_sha, expected_size=None):
    data = path.read_bytes()
    require(sha256(data) == expected_sha, f"{path}: SHA-256 mismatch")
    require(expected_size is None or len(data) == expected_size, f"{path}: size mismatch")
    return data


def local(base, link, root=ENV):
    path = (base / link).resolve()
    require(not Path(link).is_absolute() and path.is_relative_to(root) and path.exists(),
            f"{base}: invalid reference {link}")
    return path


def read_json(path):
    try:
        return json.loads(path.read_bytes())
    except ValueError as error:
        raise ValidationError(f"{path}: {error}") from error


def read_yaml(path):
    try:
        return yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as error:
        raise ValidationError(f"{path}: {error}") from error


@lru_cache(maxsize=None)
def pinned_link(url):
    match = PIN.fullmatch(url.split("#")[0])
    require(match is not None, f"Expected a content-addressed GitHub link: {url}")
    kind, revision, path = match.groups()
    path = unquote(path)
    listing = git("ls-tree", revision, "--", path).decode().strip().split("\t")
    require(len(listing) == 2 and listing[1] == path and listing[0].split()[1] == kind,
            f"{url}: path or object type mismatch")
    return revision, path


def pinned_bytes(url):
    revision, path = pinned_link(url)
    return git("show", f"{revision}:{path}")


def missing_object(object_name):
    return subprocess.run(["git", "--no-lazy-fetch", "-C", ROOT, "cat-file", "-e", object_name],
                          capture_output=True).returncode != 0


def fetch_blobs():
    # Sparse clones can download the historical inputs and results in one request.
    needs = set()
    for path in ENV.glob("runs/*/*/input/manifest.json"):
        manifest = read_json(path)
        urls = [entry["url"] for entry in manifest["inputs"]]
        if manifest["source_manifest"]:
            urls.append(manifest["source_manifest"])
        needs.update(pinned_link(url) for url in urls)
    for path in ENV.glob("results/*/*/provenance.json"):
        provenance = read_json(path)
        revision = provenance["source_publication_commit"]
        require(re.fullmatch(r"[a-f0-9]{40}", revision), "Invalid source publication revision")
        originals = [*provenance["artifacts"], provenance["evaluation_record"]]
        needs.update((revision, f"{ENV.relative_to(ROOT).as_posix()}/{entry['original_repository_path']}")
                     for entry in originals)
    blobs = {git("rev-parse", "--verify", f"{revision}:{path}").decode().strip() for revision, path in needs}
    missing = sorted(blob for blob in blobs if missing_object(blob))
    if missing:
        git("fetch", "--no-tags", "--no-write-fetch-head", "--stdin", "origin",
            input=("\n".join(missing) + "\n").encode())


def check_link(base, link, root=ENV):
    if link.startswith(("https://", "http://")):
        if PIN.match(link):
            pinned_link(link)
        return
    parsed = urlsplit(link)
    dst = local(base, unquote(parsed.path), root) if parsed.path else None
    if parsed.fragment and dst and dst.suffix == ".md":
        headings = re.findall(r"^#{1,6}\s+(.+)$", dst.read_text(encoding="utf-8"), re.M)
        anchors = {re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-") for title in headings}
        require(unquote(parsed.fragment) in anchors, f"{dst}: missing anchor {parsed.fragment}")


def csv_rows(path):
    with path.open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream, strict=True))


def validate_source_inputs(config, manifest):
    src = config["inputs"]
    revision, root = pinned_link(src["source_bundle"])
    require(root.endswith("/inputs"), f"Unexpected source bundle root: {root}")
    require(revision == src["source_revision"] == manifest["source_revision"], "Source revision mismatch")
    require(src["checksum_manifest"] == manifest["source_manifest"], "Source manifest link mismatch")
    require([entry["path_in_source_bundle"] for entry in manifest["inputs"]] == src["files"],
            "Source input list differs from the task profile")
    require(len(src["files"]) == len(set(src["files"])), "Duplicate source input paths")
    prior = {}
    if manifest["source_manifest"] is None:
        require(manifest["source_manifest_status"] == "unavailable"
                and manifest["checksum_basis"] == "computed_from_pinned_git_blobs"
                and manifest["source_manifest_note"], "Document the reconstructed source checksums")
    else:
        require(pinned_link(manifest["source_manifest"]) == (revision, f"{root}/manifest.csv")
                and manifest["source_manifest_status"] == "available"
                and manifest["checksum_basis"] == "verified_against_source_manifest",
                "Original source manifest identity or verification status mismatch")
        original = pinned_bytes(manifest["source_manifest"]).decode("utf-8")
        prior = {row["file"]: row["sha256"] for row in csv.DictReader(io.StringIO(original))}
    for entry in manifest["inputs"]:
        name = entry["path_in_source_bundle"]
        require(name.startswith("inputs/") and pinned_link(entry["url"]) ==
                (revision, f"{root}/{name.removeprefix('inputs/')}"), f"{name}: source link mismatch")
        require(sha256(pinned_bytes(entry["url"])) == entry["sha256"], f"{name}: pinned input SHA-256 mismatch")
        if prior:
            require(prior.get(name) == entry["sha256"], f"{name}: original manifest SHA-256 mismatch")
    return len(manifest["inputs"])


def validate_submissions(run_dir, manifest_path, manifest, settings, trace):
    by_path = {}
    by_job = defaultdict(set)
    entries = manifest["exact_submitted_input_snapshot"]["files"]
    for entry in entries:
        path = local(manifest_path.parent, entry["path"])
        require(path.is_relative_to(manifest_path.parent / "submitted") and path not in by_path,
                f"{path}: invalid or duplicate submitted snapshot")
        checked_file(path, entry["sha256"], entry["bytes"])
        by_path[path] = entry
        for job_id in entry["job_ids"]:
            by_job[job_id].add(path)
    require(set(by_path) == {p for p in (manifest_path.parent / "submitted").rglob("*") if p.is_file()},
            "Manifest does not cover all submitted snapshot files")
    jobs = {job["job_id"]: job for job in settings["jobs"]}
    require(len(jobs) == len(settings["jobs"]) and jobs.keys() == by_job.keys(), "Submitted job IDs mismatch")
    accepted = {e["job_id"]: e["tool"] for e in trace["events"] if e["event"] == "submission_accepted"}
    require(accepted == {job_id: job["tool"] for job_id, job in jobs.items()}, "Accepted job trace mismatch")
    for job_id, job in jobs.items():
        require({local(run_dir, ref) for ref in job["input_files"].values()} == by_job[job_id],
                f"{job_id}: submitted settings disagree with the input manifest")
    return len(by_path)


def validate_artifacts(result_dir, run, provenance, trace):
    repo_path = result_dir.parents[2].relative_to(ROOT).as_posix()
    publication = run["source_publication_commit"]
    require(re.fullmatch(r"[a-f0-9]{40}", publication), "Invalid source publication revision")
    events = {ev["artifact_id"]: ev for ev in trace["postprocessing_writes"]}
    originals, paths, generated = {}, set(), set()
    for entry in provenance["artifacts"]:
        path = local(result_dir, entry["path"])
        name = entry["original_filename"]
        require(path.is_relative_to(result_dir) and name not in originals and path not in paths,
                f"{path}: duplicate or misplaced artifact")
        data = checked_file(path, entry["sha256"])
        old = entry["original_repository_path"]
        require(Path(old).name == name and path.suffix == Path(name).suffix, f"{path}: original name mismatch")
        require(git("show", f"{publication}:{repo_path}/{old}") == data, f"{path}: original bytes mismatch")
        originals[name], paths = path, paths | {path}
        if entry["type"] != "historical_analysis_output":
            continue
        generated.add(path)
        parts = entry["filename_components"]
        artifact_id = entry["artifact_id"]
        require(artifact_id == f"sha256-{entry['sha256']}-{sha256(old.encode())[:8]}",
                f"{path}: derived artifact ID mismatch")
        event = events.pop(artifact_id)
        started = datetime.fromisoformat(event["initiated_at"])
        finished = datetime.fromisoformat(event["success_observed_at"])
        require(started <= finished and event["original_filename"] == name
                and SHA256.fullmatch(event["python_source_sha256"]), f"{path}: invalid write trace")
        require(parts["timestamp_utc"] == finished.strftime("%Y%m%dT%H%M%SZ")
                and parts["run_reference"] == run["artifact_run_reference"],
                f"{path}: filename timestamp or run reference mismatch")
        fields = ("tool_name", "timestamp_utc", "run_reference", "model_identifier", "parameters")
        require(all(re.fullmatch(r"[a-zA-Z0-9.-]+", parts[field]) for field in fields)
                and path.name == "_".join([artifact_id, *(parts[field] for field in fields)]) + path.suffix,
                f"{path}: invalid normalized filename")
        require(entry["generation_parameters"] and entry["field_sources"], f"{path}: missing filename provenance")
    require(not events and generated == set((result_dir / "artifacts").iterdir()),
            "Generated artifact inventory or postprocessing trace mismatch")
    evaluation = provenance["evaluation_record"]
    review_path = local(result_dir, evaluation["path"])
    checked_file(review_path, evaluation["sha256"])
    original_review = git("show", f"{publication}:{repo_path}/{evaluation['original_repository_path']}")
    require(sha256(original_review) == evaluation["original_sha256"], "Original evaluator review SHA-256 mismatch")
    require(provenance["report"] == "REPORT.md", "Unexpected result report")
    local(result_dir, provenance["report"])
    return originals, review_path


def mpro_failure_marker(row):
    score = float(row["Score"])
    pose_failed = row["Pose"] == "-1"
    interactions = ast.literal_eval(row["Interactions"])
    interaction_failed = bool(interactions) and interactions[0][0] == "Docking failed"
    markers = (score == 100.0, pose_failed, interaction_failed)
    require(len(set(markers)) == 1, f"Inconsistent Mpro failure markers for {row['NAMES']}: {markers}")
    reason = interactions[0][1] if interaction_failed else ""
    require(not interaction_failed or (isinstance(reason, str) and reason), "Missing Mpro failure reason")
    return all(markers), reason


def verify_mpro_exports(directory, trace, entry_ids):
    job_id = trace["output_checks"]["job_id"]
    files = {entry["original_filename"]: entry for entry in trace["workspace_evidence"]}
    score_name = f"{job_id}_docking_res.csv"
    pose_name = f"{job_id}_docking_sdf.zip"
    for name in (score_name, pose_name):
        evidence = files[name]
        checked_file(directory / name, evidence["sha256"], evidence["bytes"])
    csv_counts, successful, failures, reasons, ligands = Counter(), Counter(), Counter(), {}, {}
    for row in csv_rows(directory / score_name):
        name = row["NAMES"]
        require(name in entry_ids, f"Unexpected score export entry {name}")
        ligand = int(row["Ligand_no"])
        require(ligands.setdefault(ligand, name) == name, f"Multiple entries for ligand number {ligand}")
        failed, reason = mpro_failure_marker(row)
        csv_counts[name] += 1
        if failed:
            failures[name] += 1
            reasons.setdefault(name, reason)
            require(reasons[name] == reason, f"Multiple Mpro failure reasons for {name}")
        else:
            successful[name] += 1
    require(len(ligands) == len(set(ligands.values())), "Multiple ligand numbers for one entry")
    with ZipFile(directory / pose_name) as archive:
        require(archive.testzip() is None, "Mpro pose archive CRC check failed")
        names = [Path(name).name for name in archive.namelist() if name.lower().endswith(".sdf")]
    with_poses = set()
    for name in names:
        match = re.fullmatch(rf"{job_id}_lig_(\d+)\.sdf", name)
        require(match is not None, f"Unexpected Mpro pose filename {name}")
        ligand = int(match[1])
        require(ligand in ligands, f"Pose file has no ligand mapping: {name}")
        with_poses.add(ligands[ligand])
    require(len(names) == len(with_poses), "Duplicate pose exports")
    return [{
        "entry_id": name,
        "role": "control" if name in MPRO_CONTROLS else "candidate",
        "csv_rows": str(csv_counts[name]),
        "successful_score_rows": str(successful[name]),
        "pose_exported": "1" if name in with_poses else "0",
        "status": "docking_failed" if failures[name] else "scored",
        "failure_reason": reasons.get(name, ""),
    } for name in entry_ids]


def validate_mpro(run_dir, trace, assessment, profile, exports):
    checks = trace["output_checks"]
    coverage = local(run_dir, checks["coverage_table"])
    checked_file(coverage, checks["coverage_table_sha256"])
    entries = csv_rows(coverage)
    submitted = csv_rows(run_dir / "input/submitted/all_compounds.csv")
    entry_ids = [row["NAMES"] for row in submitted]
    require(len(entry_ids) == len(set(entry_ids)) and MPRO_CONTROLS <= set(entry_ids),
            "Mpro submitted entry IDs or controls are invalid")
    require(entries and tuple(entries[0]) == COVERAGE_COLUMNS
            and [entry["entry_id"] for entry in entries] == entry_ids,
            "Mpro coverage table disagrees with submitted entries")
    for entry in entries:
        valid_status = entry["status"] in {"scored", "docking_failed"}
        valid_counts = entry["csv_rows"].isdigit() and entry["successful_score_rows"].isdigit()
        valid_role = entry["role"] == ("control" if entry["entry_id"] in MPRO_CONTROLS else "candidate")
        require(valid_status and valid_counts and valid_role and entry["pose_exported"] in {"0", "1"},
                "Invalid Mpro coverage row")
        if entry["status"] == "docking_failed":
            require(int(entry["successful_score_rows"]) == 0 and int(entry["pose_exported"]) == 0
                    and entry["failure_reason"], f"Invalid failed Mpro coverage row: {entry['entry_id']}")
        else:
            require(int(entry["successful_score_rows"]) > 0
                    and int(entry["csv_rows"]) == int(entry["successful_score_rows"])
                    and int(entry["pose_exported"]) == 1 and not entry["failure_reason"],
                    f"Invalid scored Mpro coverage row: {entry['entry_id']}")
    scored = [entry for entry in entries if entry["status"] == "scored"]
    failed = [entry for entry in entries if entry["status"] == "docking_failed"]
    candidates = [entry for entry in entries if entry["role"] == "candidate"]
    scored_candidates = [entry for entry in scored if entry["role"] == "candidate"]
    without_sdf = [entry for entry in entries if entry["pose_exported"] == "0"]
    failed_without_sdf = [entry for entry in failed if entry["pose_exported"] == "0"]
    original = assessment["coverage"]
    counts = {
        "submitted_entries": len(entries), "candidate_entries": len(candidates), "control_entries": len(MPRO_CONTROLS),
        "csv_rows": sum(int(entry["csv_rows"]) for entry in entries),
        "successful_score_rows": sum(int(entry["successful_score_rows"]) for entry in entries),
        "failure_rows": sum(1 for entry in failed for _ in range(int(entry["csv_rows"]))),
        "scored_entries": len(scored), "scored_candidate_entries": len(scored_candidates),
        "scoring_failures": len(failed), "failed_entry_ids": [entry["entry_id"] for entry in failed],
        "entries_with_sdf": sum(int(entry["pose_exported"]) for entry in entries),
        "candidate_entries_with_sdf": sum(int(entry["pose_exported"]) for entry in candidates),
        "control_entries_with_sdf": sum(int(entry["pose_exported"]) for entry in entries if entry["role"] == "control"),
        "entries_without_sdf": len(without_sdf), "failed_entries_without_sdf": len(failed_without_sdf),
        "candidates_excluded_before_submission": profile["inputs"]["source_record_count"] - len(candidates),
    }
    require(all(checks[key] == value for key, value in counts.items()), "Mpro trace does not match per-entry coverage")
    crosswalk = {
        "submitted": "submitted_entries", "candidates": "candidate_entries",
        "controls": "control_entries", "excluded_from_docking": "candidates_excluded_before_submission",
    }
    reported = checks["assessment_reported"]
    require(all(original[key] == counts[field] for key, field in crosswalk.items()),
            "Mpro assessment disagrees with submitted-entry counts")
    require(original["docked_with_score"] == reported["docked_with_score"]
            == counts["scored_entries"] + counts["scoring_failures"],
            "Mpro agent-reported score total does not reconcile with platform failures")
    require(original["sdf_pose_gap"] == reported["sdf_pose_gap"] == counts["entries_without_sdf"],
            "Mpro agent-reported SDF gap does not reconcile with coverage")
    require(all(re.search(rf"\b{re.escape(entry['entry_id'])}\b", original["sdf_gap_detail"])
                for entry in failed), "Mpro assessment omits a failed-entry ID")
    require(checks["zip_integrity"] == "passed", "Mpro pose archive integrity was not verified")
    if exports:
        require(verify_mpro_exports(exports, trace, entry_ids) == entries, "Mpro raw exports disagree with coverage table")
    print(f"Mpro {'raw exports and coverage table' if exports else 'committed coverage table'}: "
          f"{counts['scored_entries']} scored, {counts['scoring_failures']} scoring failures, "
          f"{counts['entries_with_sdf']} SDF exports, {len(failed_without_sdf)} failed entries without an SDF")


def validate_run(run_path, profile, benchmarks, exports):
    run_dir = run_path.parent
    task_id, run_id = run_dir.parent.name, run_dir.name
    run = read_json(run_path)
    result_dir = local(run_dir, run["result_path"])
    require(result_dir == ENV / "results" / task_id / run_id, f"{run_path}: incorrect result directory")
    prov_path = local(run_dir, run["result_provenance"])
    require(prov_path == result_dir / "provenance.json", f"{run_path}: incorrect provenance path")
    prov = read_json(prov_path)
    manifest_path = local(run_dir, run["input_manifest"])
    manifest = read_json(manifest_path)
    settings_path = local(run_dir, run["submitted_settings"])
    settings = read_json(settings_path)
    trace_path = local(run_dir, run["execution_logs"])
    trace = read_json(trace_path)
    require(all(record["task_id"] == task_id and record["run_id"] == run_id
                for record in (run, prov, manifest, settings, trace)), f"{run_path}: task or run ID mismatch")
    require(prov["result_id"] == f"RESULT-{run_id}" and run["status"] == prov["execution_status"],
            f"{run_path}: result ID or status mismatch")
    require(run["source_publication_commit"] == prov["source_publication_commit"], "Source publication mismatch")
    require(all(run[key] is None and run["historical_metadata_availability"][key] == "unavailable"
                for key in MISSING_FIELDS)
            and prov["code_commit"] is None and prov["resolved_config_sha256"] is None,
            f"{run_path}: historical unknowns must be explicitly marked unavailable")

    config_path = local(run_dir, run["config_path"])
    task = local(run_dir, run["task_path"])
    require(config_path == ENV / "config/tasks" / f"{task_id}.json"
            and local(config_path.parent, profile["task_path"]) == task
            and task.name == "task.md" and task.parent.name.startswith(f"{task_id}-")
            and task.read_text(encoding="utf-8").splitlines()[0].startswith(f"# {task_id} "),
            f"{run_path}: task/profile mismatch")
    require(profile["environment"] == run["environment"] == ENV.name
            and profile["configuration_kind"] == "task_input_profile"
            and profile["profile_origin"] == "reconstructed_from_pinned_task_source",
            f"{config_path}: profile kind or origin mismatch")
    require(all(run[key] == prov[key] == profile[key] for key in ("config_id", "config_version")),
            f"{config_path}: configuration identity mismatch")
    require(run["task_config_sha256"] == prov["task_config_sha256"], f"{run_path}: profile checksum mismatch")
    checked_file(config_path, run["task_config_sha256"])
    require(run["submitted_settings_sha256"] == prov["submitted_settings_sha256"], "Settings checksum mismatch")
    checked_file(settings_path, run["submitted_settings_sha256"])
    for key, target in (("run_record", run_path), ("config_path", config_path), ("input_manifest", manifest_path),
                        ("submitted_settings", settings_path), ("execution_trace", trace_path)):
        require(local(result_dir, prov[key]) == target, f"{prov_path}: wrong {key} reference")
    source_count = validate_source_inputs(profile, manifest)
    submitted_count = validate_submissions(run_dir, manifest_path, manifest, settings, trace)
    originals, review_path = validate_artifacts(result_dir, run, prov, trace)
    benchmark = benchmarks[task_id]
    require(benchmark == local(result_dir, next(link for link in MARKDOWN_LINK.findall(review_path.read_text())
                                                if "/benchmark/definitions/" in link)),
            f"{review_path}: incorrect benchmark definition link")
    ranking = csv_rows(originals[profile["outputs"]["ranking"]])
    require(len(ranking) == profile["outputs"]["shortlist_count"], f"{result_dir}: shortlist size mismatch")
    if task_id == "TASK-002":
        require(trace["output_checks"]["job_id"] in {job["job_id"] for job in settings["jobs"]},
                "Mpro output coverage refers to an unknown submitted job")
        validate_mpro(run_dir, trace, read_json(originals["assessment.json"]), profile, exports)
    return source_count, submitted_count, len(originals), prov_path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fetch-pins", action="store_true", help="fetch missing pinned revisions from origin")
    parser.add_argument("--mpro-exports", type=Path, help="also compare the coverage table to the original CSV and ZIP")
    args = parser.parse_args()
    data_files = sorted(p for p in ENV.rglob("*") if p.suffix in {".md", ".json", ".yaml", ".yml"})
    texts = {p: p.read_text(encoding="utf-8") for p in data_files}
    revisions = {m[1] for text in texts.values() for m in PIN.findall(text)}
    missing = sorted(rev for rev in revisions if missing_object(f"{rev}^{{commit}}"))
    if missing and args.fetch_pins:
        git("fetch", "--no-tags", "--depth=1", "--filter=blob:none", "origin", *missing)
    else:
        require(not missing, f"Missing pinned Git revisions. Rerun with --fetch-pins: {', '.join(missing)}")
    if args.fetch_pins:
        fetch_blobs()

    markdown_links = 0
    for path, body in texts.items():
        if path.suffix == ".json":
            read_json(path)
        elif path.suffix in {".yaml", ".yml"}:
            read_yaml(path)
        else:
            for link in MARKDOWN_LINK.findall(body):
                check_link(path.parent, link, ROOT)
                markdown_links += 1

    profiles = {path.stem: read_json(path) for path in (ENV / "config/tasks").glob("*.json")}
    require(profiles, "No task profiles found")
    tasks = {local(ENV / "config/tasks", config["task_path"]) for config in profiles.values()}
    require(tasks == set((ENV / "tasks").glob("*/task.md")), "Task definitions and profiles differ")
    require(all(config["task_id"] == task_id for task_id, config in profiles.items()), "Task profile ID mismatch")

    benchmarks = {}
    for path in sorted((ENV / "benchmark/definitions").glob("*/benchmark.yaml")):
        bm = read_yaml(path)
        require(bm["benchmark_id"] == path.parent.name and bm["version"] > 0, f"{path}: invalid benchmark identity")
        task_id, = bm["task_ids"]
        require(task_id in profiles and task_id not in benchmarks, f"{path}: invalid benchmark task ID")
        require(local(path.parent, bm["task_definition"]) ==
                local(ENV / "config/tasks", profiles[task_id]["task_path"]), f"{path}: incorrect benchmark task link")
        protocol = local(path.parent, bm["protocol"]["definition"])
        criteria = bm["acceptance"]["criteria"]
        require(local(path.parent, urlsplit(criteria).path) == protocol, f"{path}: invalid criteria file")
        check_link(path.parent, criteria)
        for source in bm["dataset"].get("reference_tables", []):
            pinned_link(source)
        benchmarks[task_id] = protocol
    require(benchmarks.keys() == profiles.keys(), "Benchmark definitions and task profiles differ")

    sources = submitted = artifacts = 0
    results = set()
    run_paths = sorted((ENV / "runs").glob("*/*/run.json"))
    require({path.parent.parent.name for path in run_paths} == profiles.keys(), "Run and task inventories differ")
    for path in run_paths:
        s, i, a, provenance = validate_run(path, profiles[path.parent.parent.name], benchmarks, args.mpro_exports)
        sources += s
        submitted += i
        artifacts += a
        results.add(provenance)
    require(results == set((ENV / "results").glob("*/*/provenance.json")), "Result and run inventories differ")
    print(f"Validated {len(run_paths)} task/config/run/result chains and {len(benchmarks)} benchmarks.")
    print(f"Verified SHA-256 for {sources} pinned source files, {submitted} submitted files, and {artifacts} original result files.")
    print(f"Checked {markdown_links} Markdown links, {pinned_link.cache_info().currsize} pinned Git paths, and JSON/YAML syntax.")
    print("PASS")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, StopIteration, BadZipFile, subprocess.CalledProcessError) as error:
        print(f"Validation failed: {error}", file=sys.stderr)
        sys.exit(1)
