"""Check the checked-in reference run and embedded evidence without replaying it."""

import csv
from datetime import datetime, timezone
import hashlib
import io
import json
from pathlib import Path
import zipfile


def check(condition, message):
    if not condition:
        raise SystemExit(f"FAIL: {message}")


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def load(path):
    return json.loads(path.read_bytes())


def rows(path):
    with path.open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def main():
    environment = Path(__file__).resolve().parents[1]
    run_path = environment / "runs/TASK-001/RUN-20261126-001/run.json"
    run = load(run_path)
    result = (run_path.parent / run["result_path"]).resolve()
    provenance = load(result / "provenance.json")
    manifest_path = run_path.parent / run["input_manifest"]
    manifest = load(manifest_path)
    for field in ("task_id", "run_id"):
        check(run[field] == provenance[field] == manifest[field], field)
    config = run_path.parent / run["config_path"]
    check(sha256(config.read_bytes()) == run["reconstructed_task_config_sha256"]
          == provenance["reconstructed_task_config_sha256"], "repository configuration hash")

    eval_path = result / provenance["evaluation"]
    eval_bytes = eval_path.read_bytes()
    check(len(eval_bytes) == provenance["evaluation_bytes"]
          and sha256(eval_bytes) == provenance["evaluation_sha256"], "evaluation record hash")
    evaluation = json.loads(eval_bytes)
    for field in ("task_id", "run_id"):
        check(evaluation[field] == run[field], f"evaluation {field}")
    check(evaluation.get("evaluation_status") in {"completed", "partial", "pending"}, "evaluation_status")
    for stage in ("hypothesis_generation", "workflow_planning", "workflow_execution", "outcome"):
        stage_obj = evaluation.get(stage)
        check(isinstance(stage_obj, dict), f"evaluation stage {stage}")
        cls_val = stage_obj.get("classification")
        reg_val = stage_obj.get("regression")
        check(cls_val in {0, 1, None} and not isinstance(cls_val, bool), f"evaluation {stage} classification")
        check(reg_val is None or (isinstance(reg_val, (int, float)) and not isinstance(reg_val, bool) and 0 <= reg_val <= 10),
              f"evaluation {stage} regression")

    artifacts = {}
    for entry in provenance["artifacts"]:
        name = entry["original_filename"]
        check(name not in artifacts, f"duplicate original filename {name}")
        path = result / entry["path"]
        timestamp = datetime.fromtimestamp(entry["original_mtime_unix_ns"] // 1_000_000_000, timezone.utc)
        check(entry["timestamp_utc"] == timestamp.strftime("%Y%m%dT%H%M%SZ"), f"filename timestamp {name}")
        components = ("artifact_id", "tool", "timestamp_utc", "run_reference", "model_identifier", "filename_parameters")
        expected = "_".join(entry[field] for field in components) + Path(name).suffix.lower()
        check(path.name == entry["stored_filename"] == expected, f"stored filename {name}")
        check(entry["artifact_id"] == "sha256-" + entry["sha256"][:16], f"artifact ID {name}")
        check(entry["run_reference"].upper() == run["run_id"], f"filename run reference {name}")
        artifacts[name] = path
        data = (result / entry["path"]).read_bytes()
        check(len(data) == entry["bytes"] and sha256(data) == entry["sha256"], entry["path"])

    check(len(set(artifacts.values())) == len(artifacts), "unique stored artifact paths")
    original = load(artifacts["verification.json"])
    embedded = provenance["embedded_evidence"]
    with zipfile.ZipFile(result / embedded["container"]) as document:
        bundle = document.read(embedded["member"])
    check(sha256(bundle) == embedded["sha256"], "embedded archive hash")

    with zipfile.ZipFile(io.BytesIO(bundle)) as archive:
        index = json.loads(archive.read(embedded["index"]))
        check(set(index) == set(archive.namelist()) - {embedded["index"]}, "archive index membership")
        for member, digest in index.items():
            check(sha256(archive.read(member)) == digest, member)
        for name in original["required_deliverables"]:
            data = artifacts[name].read_bytes()
            check(sha256(data) == index[f"reference_run/{name}"], name)
            if name != "verification.json":
                check(sha256(data) == original["other_required_sha256"][name], name)
        for item in manifest["inputs"]:
            data = (manifest_path.parent / item["path"]).read_bytes()
            member = f"reference_run/original_input/{item['original_filename']}"
            check(sha256(data) == item["sha256"] == index[member], member)

        screening = rows(artifacts["compound_screening.csv"])
        comparison = rows(artifacts["compound_comparison.csv"])
        graphs = {row["id"]: row["inchikey"] for row in screening}
        ids = {str(i) for i in range(1, 33)}
        check(len(screening) == len(comparison) == 32 and set(graphs) == ids
              and graphs == {row["id"]: row["inchikey"] for row in comparison}, "compound identity join")
        eligible = {row["id"] for row in screening if row["neutral_screen_eligible"] == "True"}
        passed = sum(row["five_criteria"] == "pass" for row in screening)
        check(len(eligible) == original["counts"]["eligible"]
              and passed == original["counts"]["criterion_pass"], "screening counts")
        check(all(row["lead_optimisation"] == "no" for row in comparison), "lead disposition")
        tables = {}
        for role, file, field, columns in (
            ("activity", "activity_predictions.csv", "endpoint", 11),
            ("environmental", "environmental_assessment.csv", "endpoint", 16),
            ("docking", "docking_results.csv", "pdb", 7),
        ):
            table = rows(artifacts[file])
            keys = {(row["id"], row[field]) for row in table}
            check(len(keys) == len(table) == 32 * columns == original["counts"][role]
                  and {row["id"] for row in table} == ids
                  and len({row[field] for row in table}) == columns, file)
            tables[role] = table
        check(all(not row["class_call"] for row in tables["activity"]), "activity calls")
        check(all(not row["decision_score"] for row in tables["activity"] if row["id"] not in eligible),
              "activity identity holds")
        check(all(not row["value"] and not row["independent_class"]
                  for row in tables["environmental"] if row["id"] not in eligible), "environment identity holds")
        check(all(not row["value"] for row in tables["environmental"]
                  if row["endpoint"] in {"water_half_life", "soil_half_life", "sediment_half_life"}),
              "compartment persistence coverage")

        # Endpoint-status classification: unavailable/failed persistence endpoints must carry
        # an explicit status, not merely blank result values.
        env_rows = tables["environmental"]
        unexecuted = {"water_half_life", "sediment_half_life", "fish_acute_NIC",
                      "earthworm_CONCERT", "algae_classification", "activated_sludge_EC50"}
        gated = {"trout_96h_LC50", "soil_half_life", "daphnia_48h_LC50"}
        check(all(row["validation_status"] == "" and row["query_status"] in {"no_compatible_executed_model", "identity_hold"}
                  for row in env_rows if row["endpoint"] in unexecuted),
              "unexecuted endpoint statuses")
        check(all(row["validation_status"] == "validation_gate_failed"
                  and row["query_status"] in {"validation_gate_failed", "identity_hold"}
                  for row in env_rows if row["endpoint"] in gated),
              "validation-gate-failed endpoint statuses")
        allowed_query = {"identity_hold", "outside_domain", "negative_screen", "positive_screen",
                         "supported_numeric_screen", "in_domain_without_supported_class_call",
                         "no_compatible_executed_model", "validation_gate_failed"}
        check(all(row["query_status"] in allowed_query for row in env_rows), "environment query vocabulary")
        check(all(row["query_status"] == "identity_hold" for row in env_rows if row["id"] not in eligible),
              "environment identity-hold statuses")
        check(all(row["validation_status"] == "validated_screen" for row in env_rows if row["value"]),
              "environment valued rows validated")
        check(all(row["independent_class"] for row in env_rows
                  if row["query_status"] in {"positive_screen", "negative_screen"}),
              "environment screen classes")
        check(all(row["decision_score"] for row in tables["activity"]
                  if row["status"] == "descriptive_only"), "activity descriptive scores")
        check(all(row["status"] in {"descriptive_only", "identity_hold"}
                  for row in tables["activity"] if row["validation_status"] == ""),
              "activity blank-validation statuses")
        check(all(row["status"] == "identity_hold"
                  for row in tables["activity"] if row["validation_status"] == "insufficient_training_data"),
              "activity insufficient-training statuses")
        check(all(not row["decision_score"] for row in tables["activity"]
                  if row["status"] != "descriptive_only"), "activity descriptive-only exclusivity")

        # Apply the gate to stored metrics. Coordinates are not used to derive them.
        controls = rows(artifacts["target_validation_summary.csv"])
        gates = {}
        for row in controls:
            native = json.loads(row["native_donors_A"])
            observed = json.loads(row["top_donors_A"])
            passed_gate = float(row["top_RMSD_A"]) <= 2 and all(
                name in observed and abs(distance - observed[name]) <= 0.4 for name, distance in native.items()
            )
            check(passed_gate == (row["seed_pass"] == "True"), f"control {row['pdb']} {row['seed']}")
            gates.setdefault(row["pdb"], {})[row["seed"]] = passed_gate
            check(f"reference_run/{row['pose_file']}" in index, row["pose_file"])
        check(len(controls) == original["counts"]["controls"] == 16 and len(gates) == 8
              and all(set(seeds) == {"47017", "91243"} for seeds in gates.values()), "control seed coverage")
        passing = {target for target, seeds in gates.items() if all(seeds.values())}
        check(passing == set(original["counts"]["two_seed_pass"]), "two-seed controls")
        check(all((row["pdb"] in passing) == (row["both_seeds_pass"] == "True") for row in controls),
              "two-seed table flags")

        poses = [row for row in tables["docking"] if row["pose_file"]]
        targets = {"3K8X", "3RIF"}
        check({(row["id"], row["pdb"]) for row in poses}
              == {(compound, target) for compound in eligible for target in targets}
              and len(poses) == original["counts"]["actual_docked_pairs"] and targets <= passing, "pose coverage")
        for row in poses:
            data = archive.read(f"reference_run/{row['pose_file']}").decode()
            scores = [float(line.split()[3]) for line in data.splitlines() if line.startswith("REMARK VINA RESULT:")]
            check(scores == json.loads(row["all_scores"]) and len(scores) == int(row["pose_count"])
                  and scores and scores[0] == float(row["top_score_nominal_kcal_mol"]), row["pose_file"])
        check(all(not row["top_score_nominal_kcal_mol"] for row in tables["docking"] if not row["pose_file"]),
              "unscored docking rows")
        priorities = {row["id"] for row in comparison if row["category"] == "3"}
        positive = {row["id"] for row in tables["environmental"] if row["endpoint"] == "ready_biodegradation"
                    and row["query_status"] == "positive_screen"}
        check(priorities == positive == {"12", "13", "14", "15", "18"}, "environmental priorities")

    print(f"PASS: {len(artifacts)} normalized artifact filenames")
    print(f"PASS: {len(index)} embedded hashes and {len(original['required_deliverables'])} reference-run deliverables")
    print(f"PASS: {len(screening)} source records, {len(eligible)} eligible, {passed} screening passes")
    print(f"PASS: gate flags from stored metrics for {len(controls)} controls, score annotations for {len(poses)} candidate poses, {len(priorities)} environmental priorities")


if __name__ == "__main__":
    main()
