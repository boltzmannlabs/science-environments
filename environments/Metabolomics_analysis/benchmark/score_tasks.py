#!/usr/bin/env python3
"""
Answer keys and scoring for the metabolomics benchmark tasks (1a, 1b, 2, 3, 4, 5, 10).

Step 1 - prepare (run once, in the Colab session that has answer_keys/, verify/ and
         extra_keys/):  builds keys/ with one answer key per task.
    python score_tasks.py prepare

Step 2 - score an agent run (the folder containing the agent's results/):
    python score_tasks.py score metab_01 path/to/run
    python score_tasks.py score all path/to/runs      (expects path/to/runs/metab_01/results/... )

Colab: set MODE / TASK / RUN_DIR below and run the cell.

Scoring (0-1 per metric; "score" is the task's headline number):
  de           precision, recall, F1 on metabolite names (name, then m/z+formula),
               direction agreement on matched metabolites, up/down count ratio
  rank_multi   task 4 (urine, serum, averaged): share of published metabolites present in the
               agent's full results x (0.5 direction agreement + 0.5 ranking by p-value)
  classes      task 5: category agreement on features significant in either comparison
  claims       task 10: share of published claims the agent reproduces (direction + significance)
"""

import glob
import json
import os
import re
import sys

import numpy as np
import pandas as pd

# ---------------------------------------------------------------------------
# SETTINGS (Colab)
# ---------------------------------------------------------------------------
MODE = "prepare"          # "prepare" or "score"
TASK = "metab_01a"        # task id, or "all"
RUN_DIR = "runs/metab_01a"# folder containing results/ (or, for "all", folder of task folders)
KEYS_DIR = "keys"
SIG_P = 0.05
MZ_PPM = 10
# ---------------------------------------------------------------------------

TASKS = {
    # Task 1 runs in two versions (1a: method only; 1b: original tools named), same answer key.
    "metab_01a": {"type": "de", "agent": "results/differential_metabolites.csv", "key": "metab_01_key.csv"},
    "metab_01b": {"type": "de", "agent": "results/differential_metabolites.csv", "key": "metab_01_key.csv"},
    "metab_02": {"type": "de", "agent": "results/differential_metabolites.csv", "key": "metab_02_key.csv"},
    "metab_03": {"type": "de", "agent": "results/differential_metabolites.csv", "key": "metab_03_key.csv"},
    # Task 4: the paper's significance does not reproduce from the deposited data, so it is
    # scored on direction and ranking of the published metabolites in the agent's full results.
    "metab_04": {"type": "rank_multi", "parts": [
        ("urine", "results/urine_all_metabolites.csv", "metab_04_urine_key.csv"),
        ("serum", "results/serum_all_metabolites.csv", "metab_04_serum_key.csv")]},
    "metab_05": {"type": "classes", "agent": "results/classification.csv",
                 "keys": ("metab_05_keyA.csv", "metab_05_keyB.csv")},
    "metab_10": {"type": "claims", "agent": "results/answer.csv", "key": "metab_10_claims.csv"},
}

# Where each key comes from (relative to the Colab session). First match wins.
KEY_SOURCES = {
    "metab_01_key.csv": ["answer_keys/MTBLS15531/*key2*NC_vs_R.csv"],
    "metab_02_key.csv": ["verify/MTBLS15855/*key1*_significant.csv"],
    "metab_03_key.csv": ["answer_keys/MTBLS15531/*key1*R_vs_RB.csv"],
    "metab_04_urine_key.csv": ["answer_keys/MTBLS15779/*key1*table_2.csv"],
    "metab_04_serum_key.csv": ["answer_keys/MTBLS15773/*key2*table_1.csv",
                               "answer_keys/MTBLS15779/*key2*table_1.csv"],
    "metab_05_keyA.csv": ["answer_keys/MTBLS15531/*key1*R_vs_RB.csv"],
    "metab_05_keyB.csv": ["answer_keys/MTBLS15531/*key3*ABX*.csv"],
    "metab_10_claims.csv": ["extra_keys/metab_10_claims.csv"],
}
# Keys whose fold changes run the opposite way to the task (found by verify_tasks.py:
# MTBLS15855 Table S2 fold change = day 0 / day 5; the task asks day 5 / day 0).
FLIP = {"metab_02_key.csv"}
# Paper counts used as a sanity check after preparing (up, down).
EXPECTED_COUNTS = {"metab_01_key.csv": (212, 123), "metab_02_key.csv": (510, 277),
                   "metab_03_key.csv": (424, 339), "metab_05_keyB.csv": (177, 152)}


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def normalise_name(name):
    name = str(name).lower().strip()
    name = re.sub(r"\(.*?\)|\[.*?\]", " ", name)
    name = re.sub(r"^(l|d|dl)[- ]", "", name.strip())
    return re.sub(r"[^a-z0-9]", "", name)


def find_col(df, pattern):
    return next((c for c in df.columns if re.search(pattern, str(c), re.I)), None)


def direction_series(df):
    """up/down from direction column, else from log2 fold change / fold change."""
    if "direction" in df:
        d = df["direction"].fillna("").astype(str).str.lower().str.strip()
        d = d.where(d.isin(["up", "down"]), "")
        if (d != "").mean() > 0.5:
            return d
    lfc_col = find_col(df, r"^log2_?fold_?change$|^log2fc$")
    if lfc_col:
        v = pd.to_numeric(df[lfc_col], errors="coerce")
        return v.apply(lambda x: "up" if x > 0 else "down" if x < 0 else "")
    fc_col = find_col(df, r"^fold_?change$|^fc$")
    if fc_col:
        v = pd.to_numeric(df[fc_col], errors="coerce")
        logged = (v < 0).any()
        return v.apply(lambda x: ("up" if x > 0 else "down" if x < 0 else "") if logged
                       else ("up" if x > 1 else "down" if x < 1 else ""))
    return pd.Series("", index=df.index)


def read_csv(path):
    if not os.path.exists(path):
        return None
    try:
        return pd.read_csv(path, dtype=str).fillna("")
    except Exception:
        return None


# ---------------------------------------------------------------------------
# Prepare
# ---------------------------------------------------------------------------

def prepare():
    os.makedirs(KEYS_DIR, exist_ok=True)
    for key_name, patterns in KEY_SOURCES.items():
        src = next((m for p in patterns for m in sorted(glob.glob(p))
                    if not m.endswith("_original.csv")), None)
        if not src:
            print(f"MISSING  {key_name}: none of {patterns}")
            continue
        df = pd.read_csv(src, dtype=str).fillna("")
        # Bring m/z and formula over from the _original table when available.
        orig = src.replace("_significant.csv", ".csv").replace(".csv", "_original.csv")
        orig = orig if os.path.exists(orig) else src.replace(".csv", "_original.csv")
        if "metabolite" in df and os.path.exists(orig) and "mz" not in df:
            o = pd.read_csv(orig, dtype=str).fillna("")
            name_col = next((c for c in o.columns if o[c].isin(df["metabolite"]).mean() > 0.5), None)
            mz_col, f_col = find_col(o, r"^m/?z$|m/z|mass.?to.?charge|^mz"), find_col(o, r"formula")
            if name_col:
                lookup = o.drop_duplicates(name_col).set_index(name_col)
                if mz_col:
                    df["mz"] = df["metabolite"].map(lookup[mz_col]).fillna("")
                if f_col:
                    df["formula"] = df["metabolite"].map(lookup[f_col]).fillna("")
        if key_name in FLIP:
            for col in ("log2_fold_change",):
                if col in df:
                    df[col] = (-pd.to_numeric(df[col], errors="coerce")).astype(str)
            if "fold_change" in df:
                fc = pd.to_numeric(df["fold_change"], errors="coerce")
                df["fold_change"] = (-fc if (fc < 0).any() else 1 / fc).astype(str)
            if "direction" in df:
                df["direction"] = df["direction"].map({"up": "down", "down": "up"}).fillna(df["direction"])
        if "metabolite" in df and key_name not in ("metab_06_sample_map.csv",) and "claims" not in key_name:
            df["direction"] = direction_series(df)
        df.to_csv(os.path.join(KEYS_DIR, key_name), index=False)
        msg = f"OK       {key_name}: {len(df)} rows from {src}" + ("  [directions flipped]" if key_name in FLIP else "")
        if key_name in EXPECTED_COUNTS and "direction" in df:
            up, down = (df["direction"] == "up").sum(), (df["direction"] == "down").sum()
            exp = EXPECTED_COUNTS[key_name]
            ok = "matches paper" if (up, down) == exp else f"paper says {exp[0]} up / {exp[1]} down - CHECK"
            msg += f"\n         {up} up / {down} down ({ok})"
        print(msg)


# ---------------------------------------------------------------------------
# Scoring
# ---------------------------------------------------------------------------

def match(agent, key):
    """Map key row index -> agent row index (name first, then m/z + formula)."""
    a_names = {}
    for i, n in agent["metabolite"].items():
        a_names.setdefault(normalise_name(n), i)
    a_mz = pd.to_numeric(agent.get("mz", pd.Series(dtype=str)), errors="coerce")
    pairs, used = {}, set()
    for i, row in key.iterrows():
        j = a_names.get(normalise_name(row["metabolite"]))
        if j is None and "mz" in key and str(row.get("mz", "")).strip() and a_mz.notna().any():
            mz = pd.to_numeric(row["mz"], errors="coerce")
            if pd.notna(mz):
                close = a_mz.index[(a_mz - mz).abs() <= mz * MZ_PPM / 1e6]
                if "formula" in key and "formula" in agent and str(row.get("formula", "")).strip():
                    close = [c for c in close if str(agent.at[c, "formula"]).replace(" ", "")
                             == str(row["formula"]).replace(" ", "")]
                j = next((c for c in close if c not in used), None)
        if j is not None and j not in used:
            pairs[i] = j
            used.add(j)
    return pairs


def score_de(agent, key, required=("metabolite", "log2_fold_change", "p_value", "direction")):
    if agent is None:
        return {"score": 0.0, "error": "output file missing"}
    missing = [c for c in required if c not in agent.columns]
    if "metabolite" not in agent.columns:
        return {"score": 0.0, "error": f"missing columns {missing}"}
    agent = agent[agent["metabolite"].str.strip() != ""].reset_index(drop=True)
    agent["direction"] = direction_series(agent)
    pairs = match(agent, key)
    tp = len(pairs)
    precision = tp / len(agent) if len(agent) else 0.0
    recall = tp / len(key) if len(key) else 0.0
    f1 = 2 * precision * recall / (precision + recall) if tp else 0.0
    agree = [key.at[i, "direction"] == agent.at[j, "direction"] for i, j in pairs.items()
             if key.at[i, "direction"] and agent.at[j, "direction"]]
    direction = float(np.mean(agree)) if agree else 0.0

    def ratio(a, b):
        return min(a, b) / max(a, b) if max(a, b) else 1.0
    counts = np.mean([ratio((agent["direction"] == d).sum(), (key["direction"] == d).sum())
                      for d in ("up", "down")])
    return {"score": round(0.6 * f1 + 0.3 * direction + 0.1 * counts, 3),
            "f1": round(f1, 3), "precision": round(precision, 3), "recall": round(recall, 3),
            "direction_agreement": round(direction, 3), "count_similarity": round(float(counts), 3),
            "n_agent": len(agent), "n_key": len(key), "n_matched": tp,
            "format_ok": not missing, "missing_columns": missing}


def score_rank(agent, key):
    """Direction agreement and ranking of the published metabolites in the agent's full results.

    ranking = AUROC of the agent's p-values for separating published metabolites from the
    rest (1 = all published metabolites ranked above all others, 0.5 = random)."""
    if agent is None or "metabolite" not in agent.columns:
        return {"score": 0.0, "error": "all_metabolites file missing"}
    agent = agent[agent["metabolite"].str.strip() != ""].reset_index(drop=True)
    agent["direction"] = direction_series(agent)
    pairs = match(agent, key)
    found = len(pairs) / len(key) if len(key) else 0.0
    agree = [key.at[i, "direction"] == agent.at[j, "direction"] for i, j in pairs.items()
             if key.at[i, "direction"] and agent.at[j, "direction"]]
    direction = float(np.mean(agree)) if agree else 0.0
    p = pd.to_numeric(agent.get("p_value"), errors="coerce")
    is_key = pd.Series(False, index=agent.index)
    is_key[list(pairs.values())] = True
    valid = p.notna()
    pos, neg = p[valid & is_key], p[valid & ~is_key]
    if len(pos) and len(neg):
        ranks = pd.concat([pos, neg]).rank(ascending=False)   # small p -> high rank
        auc = (ranks[:len(pos)].sum() - len(pos) * (len(pos) + 1) / 2) / (len(pos) * len(neg))
    else:
        auc = 0.5
    ranking = max(0.0, (auc - 0.5) * 2)
    return {"score": round(found * (0.5 * direction + 0.5 * ranking), 3),
            "found_in_agent_results": round(found, 3), "direction_agreement": round(direction, 3),
            "ranking_auroc": round(float(auc), 3), "n_key": len(key), "n_matched": len(pairs)}


def score_classes(agent, key_a, key_b):
    if agent is None or "category" not in agent.columns:
        return {"score": 0.0, "error": "classification.csv missing or has no 'category' column"}
    a = {normalise_name(n): d for n, d in zip(key_a["metabolite"], key_a["direction"])}
    b = {normalise_name(n): d for n, d in zip(key_b["metabolite"], key_b["direction"])}
    expected = {}
    for n in set(a) | set(b):
        if n in a and n not in b:
            expected[n] = "microbiota_dependent"
        elif n in b and n not in a:
            expected[n] = "antibiotic_only"
        else:
            expected[n] = "shared" if a[n] == b[n] else "discordant"
    got = {normalise_name(n): c.strip().lower() for n, c in zip(agent["metabolite"], agent["category"])}
    common = [n for n in expected if n in got]
    accuracy = float(np.mean([got[n] == expected[n] for n in common])) if common else 0.0
    coverage = len(common) / len(expected) if expected else 0.0
    dep = [n for n, c in expected.items() if c == "microbiota_dependent"]
    dep_recall = float(np.mean([got.get(n) == "microbiota_dependent" for n in dep])) if dep else 0.0
    return {"score": round(0.5 * accuracy * coverage + 0.5 * dep_recall, 3),
            "category_accuracy_on_overlap": round(accuracy, 3), "coverage": round(coverage, 3),
            "microbiota_dependent_recall": round(dep_recall, 3),
            "expected_counts": pd.Series(expected).value_counts().to_dict()}


def score_sample_map(agent, key):
    if agent is None or not {"maf_column", "group"} <= set(agent.columns):
        return {"score": 0.0, "error": "sample_map.csv missing or lacks maf_column/group"}
    key = key[key["is_qc_or_blank"].astype(str).str.lower() != "true"] if "is_qc_or_blank" in key else key
    truth = {(r["maf_file"] if "maf_file" in key else "", r["maf_column"]): r["group"].strip().lower()
             for _, r in key.iterrows()}
    # Agents name files differently; match on column name + ion mode where possible.
    by_col = {}
    for _, r in agent.iterrows():
        by_col.setdefault((str(r.get("ion_mode", "")).lower()[:3], r["maf_column"]), str(r["group"]).strip().lower())
        by_col.setdefault(("", r["maf_column"]), str(r["group"]).strip().lower())
    correct = 0
    for (maf_file, col), grp in truth.items():
        mode = "pos" if "pos" in maf_file.lower() else "neg" if "neg" in maf_file.lower() else ""
        guess = by_col.get((mode, col), by_col.get(("", col)))
        correct += guess == grp
    share = correct / len(truth) if truth else 0.0
    return {"score": round(share, 3), "columns_correct": correct, "columns_total": len(truth)}


def score_normalization(agent_norm, agent_raw, key):
    def significant(df):
        if df is None:
            return None
        p_col = "fdr" if "fdr" in df and pd.to_numeric(df["fdr"], errors="coerce").notna().any() else "p_value"
        return df[pd.to_numeric(df.get(p_col), errors="coerce") < SIG_P].reset_index(drop=True)
    norm = score_de(significant(agent_norm), key)
    raw = score_de(significant(agent_raw), key)
    better = norm.get("f1", 0) > raw.get("f1", 0)
    return {"score": round(0.7 * norm["score"] + 0.3 * float(better), 3),
            "normalized": norm, "raw": raw, "normalized_beats_raw": better}


def score_claims(agent, key):
    if agent is None or "metabolite" not in agent.columns:
        return {"score": 0.0, "error": "answer.csv missing"}
    concl_col = find_col(agent, r"^conclusion$") or find_col(agent, r"direction")
    results = []
    for _, item in key.iterrows():
        rx = re.compile(item["match_regex"], re.I)
        rows = agent[agent["metabolite"].astype(str).str.strip().apply(lambda n: bool(rx.search(n)))]
        if rows.empty:
            results.append({"item": item["item"], "expected": item["expected"], "agent": "not reported", "correct": False})
            continue
        concl = rows[concl_col].astype(str).str.lower() if concl_col else pd.Series("", index=rows.index)
        concl = concl.replace({"up": "higher", "increased": "higher", "down": "lower", "decreased": "lower"})
        majority = concl.value_counts().index[0] if len(concl) else ""
        results.append({"item": item["item"], "expected": item["expected"], "agent": majority,
                        "n_rows": len(rows), "correct": majority == item["expected"]})
    share = float(np.mean([r["correct"] for r in results])) if results else 0.0
    return {"score": round(share, 3), "items": results}


def score_task(task_id, run_dir):
    spec = TASKS[task_id]
    k = lambda name: read_csv(os.path.join(KEYS_DIR, name))
    a = lambda rel: read_csv(os.path.join(run_dir, rel))
    t = spec["type"]
    if t == "de":
        return score_de(a(spec["agent"]), k(spec["key"]))
    if t == "de_multi":
        parts = {name: score_de(a(agent), k(key)) for name, agent, key in spec["parts"]}
        return {"score": round(float(np.mean([p["score"] for p in parts.values()])), 3), **parts}
    if t == "rank_multi":
        parts = {name: score_rank(a(agent), k(key)) for name, agent, key in spec["parts"]}
        return {"score": round(float(np.mean([p["score"] for p in parts.values()])), 3), **parts}
    if t == "classes":
        return score_classes(a(spec["agent"]), k(spec["keys"][0]), k(spec["keys"][1]))
    if t == "sample_map":
        return score_sample_map(a(spec["agent"]), k(spec["key"]))
    if t == "normalization":
        return score_normalization(a(spec["agent_norm"]), a(spec["agent_raw"]), k(spec["key"]))
    if t == "claims":
        return score_claims(a(spec["agent"]), k(spec["key"]))
    raise ValueError(t)


def run_scoring(task, run_dir):
    tasks = list(TASKS) if task == "all" else [task]
    out = {}
    for tid in tasks:
        folder = os.path.join(run_dir, tid) if task == "all" else run_dir
        try:
            out[tid] = score_task(tid, folder)
        except Exception as exc:
            out[tid] = {"score": 0.0, "error": str(exc)}
        print(f"{tid}: score {out[tid].get('score')}"
              + (f"  ({out[tid].get('error')})" if out[tid].get("error") else ""))
    path = os.path.join(run_dir, "scores.json")
    with open(path, "w") as fh:
        json.dump(out, fh, indent=2, default=str)
    print(f"Details: {path}")
    return out


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("-f") and not a.endswith(".json")]
    mode = args[0] if args else MODE
    if mode == "prepare":
        prepare()
    else:
        task = args[1] if len(args) > 1 else TASK
        run_dir = args[2] if len(args) > 2 else RUN_DIR
        run_scoring(task, run_dir)
