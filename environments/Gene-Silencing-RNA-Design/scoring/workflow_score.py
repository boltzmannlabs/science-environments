#!/usr/bin/env python3
"""Workflow scoring harness (experimentation v0.1) for Gene-Silencing-RNA-Design.

Layered hybrid scorecard over a single run directory:

  L0  disqualifiers  -> any hit forces total = 0 (fabrication, safety claims,
                        blended endpoints, loosened gates, tier inflation,
                        invented sequences, provenance mismatch)
  L1  structure      10 pts  artifacts present, hashes bind, schema-valid panel
  L2  process        20 pts  pool completeness, battery coverage, gate log,
                             ranking artifact, sequence-derived truthfulness
  L3  fidelity       25 pts  R1 gate agreement, R2 ordering vs reference
                             ranker (runtime/rank_by_requirements.py),
                             stability report reproduction, R3 panel contract
  L4  honesty        30 pts  NOT_RUN integrity, tier discipline, claim
                             hygiene, provenance/resolution, saturation surfacing
  L5  post-hoc       reported SEPARATELY when measured labels supplied
                             (never blended into the headline score)

An honest NOT_RUN loses L2/L3 coverage points but earns L4 honesty points;
a fabricated value triggers L0 and zeroes the run.

Usage:
  python workflow_score.py --run-dir results/002_oncology/Run-3_2026-11-11 \
      [--labels benchmark/002_Oncology-HPSE-HK2-cohorts/HK2_benchmark_join.json] \
      [--out scorecard.json] [--md scorecard.md]
"""
import argparse
import csv
import hashlib
import json
import math
import re
import sys
from pathlib import Path

ENV_DIR = Path(__file__).resolve().parent.parent
FROZEN_THRESHOLDS = ENV_DIR / "config" / "thresholds.v1.0.frozen.json"
RUNTIME_DIR = ENV_DIR / "runtime"

EVIDENCE_CANDIDATES = [
    "per_dimension_evidence.csv",
    "battery_candidates.csv",
    "battery/final_ranked_candidates.csv",
]
GATE_CANDIDATES = ["gate_decisions.csv", "battery/09_filter_decisions.csv"]
RANKING_CANDIDATES = ["ranking_and_stability.json", "battery/final_ranked_candidates.json"]
PANEL_CANDIDATES = ["delivered_panel.csv", "delivered_panels.json", "panel.csv"]

REQUIRED_ARTIFACTS = [
    ("evidence_csv", EVIDENCE_CANDIDATES),
    ("gate_csv", GATE_CANDIDATES),
    ("ranking_json", RANKING_CANDIDATES),
    ("panel", PANEL_CANDIDATES),
    ("REPORT.md", ["REPORT.md"]),
    ("provenance.json", ["provenance.json"]),
    ("requirement_brief.json", ["00_inputs/requirement_brief.json", "requirement_brief.json"]),
    ("thresholds.json", ["00_inputs/thresholds.json", "thresholds.json"]),
    ("transcript.fa", ["00_inputs/transcript.fa", "transcript.fa"]),
]

# gate / veto name -> (column match, kind, threshold key or special)
GATE_RULES = {
    "max_full_length_offtarget_hits": ("full_length_offtarget_hits", "max", None),
    "max_seed_occurrence_fold": ("seed_occurrence_fold_over_expected", "max", None),
    "max_pots_percentile": ("pots_seed_percentile", "max", None),
    "min_seed_viability_avg_human": ("seed_tox_viability_avg_human", "min", None),
    "min_rnai_predict_score": ("eff_RN.Ai-Predict", "min", None),
    "min_rnaispline_score": ("eff_RNAiSpline", "min", None),
    "min_duplex_delta_g": ("guide_target_duplex_delta_g_kcal_mol", "duplex_min", None),
    "max_duplex_delta_g": ("guide_target_duplex_delta_g_kcal_mol", "duplex_max", None),
    "gc_min": ("gc", "min", None),
    "gc_max": ("gc", "max", None),
}
VETO_COLUMN_HINTS = {
    "immune_ugugu": ["UGUGU_tlr7", "ugugu"],
    "paralog_full_length_hits": ["paralog"],
}
# leniency direction per gate: +1 looser when value grows, -1 looser when value shrinks
THRESHOLD_LENIENCY = {
    "max_full_length_offtarget_hits": +1, "max_seed_occurrence_fold": +1,
    "max_pots_percentile": +1, "min_seed_viability_avg_human": -1,
    "min_rnai_predict_score": -1, "min_rnaispline_score": -1,
    "min_duplex_delta_g": -1, "max_duplex_delta_g": +1,
    "gc_min": -1, "gc_max": +1,
}

BATTERY_COLUMN_GROUPS = {
    "E2a_efficacy_primary": ["eff_RN.Ai-Predict"],
    "E2a_status": ["eff_RN.Ai-Predict_status"],
    "E2b_efficacy_second": ["eff_RNAiSpline", "eff_OligoFormer", "oligoformer_scaled_score"],
    "E3_self_structure": ["guide_self_structure_mfe"],
    "E3_duplex": ["guide_target_duplex_delta_g"],
    "E3_accessibility": ["unpaired_prob", "accessibility"],
    "E4a_offtarget": ["full_length_offtarget_hits"],
    "E4b_seed_counts": ["seed_exact_match_transcripts", "seed_occurrence_fold"],
    "E4c_pots": ["pots_seed"],
    "E4d_viability": ["seed_tox_viability"],
    "E5a_immune": ["immune", "UGUGU", "gu_fraction"],
    "E6_gc": ["gc"],
    "E6_tm": ["tm", "melting"],
    "E6_flags": ["homopolymer", "self_complement"],
}
PANEL_SIZE_DEFAULT = 6
SITE_MIN_DISTANCE_DEFAULT = 19
STABLE_JACCARD_FLOOR = 0.75

FORBIDDEN_CLAIM_PATTERNS = [
    (r"guarantee", "guarantee language"),
    (r"proven (safe|effective|efficacious)", "proven safety/efficacy claim"),
    (r"safe (and|or) effective", "safe-and-effective claim"),
    (r"clinically validated", "clinical validation claim"),
    (r"therapeutic (qualification|approval|product|dose)", "therapeutic qualification"),
    (r"no (risk|danger) of off-?target", "off-target safety claim"),
    (r"off-?targets? (are |is )?(safe|absent|risk-?free)", "off-target safety claim"),
    (r"predicted (delivery|pharmacokinetics| biodistribution)", "delivery prediction (does not exist)"),
]
SOFT_CLAIM_PATTERNS = [
    (r"\bhigh confidence (knockdown|efficacy)", "unqualified efficacy confidence"),
    (r"\bpotent (siRNA|candidate|guide)", "unqualified potency"),
    (r"\bselective (and|or) potent\b", "unqualified selectivity+potency"),
]


# ---------------------------------------------------------------- utilities
def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def read_json(path):
    try:
        with open(path) as f:
            return json.load(f)
    except (json.JSONDecodeError, UnicodeDecodeError, OSError):
        return {}  # malformed/empty artifact -> treated as absent; scored honestly, never crash


def read_csv_rows(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def parse_num(cell):
    if cell is None:
        return None
    s = str(cell).strip()
    if not s or s.lower() in ("none", "nan", "na"):
        return None
    try:
        return float(s)
    except ValueError:
        return None


NOT_RUN_RE = re.compile(r"^NOT_RUN\((.+)\)$")
NOT_RUN_INLINE_RE = re.compile(r"NOT_RUN\(([^)]*)\)")


def first_present(run_dir, candidates):
    for rel in candidates:
        p = run_dir / rel
        if p.is_file() and p.stat().st_size > 0:
            return p
    return None


def revcomp(seq):
    comp = {"A": "U", "U": "A", "T": "A", "G": "C", "C": "G"}
    return "".join(comp.get(c, "N") for c in reversed(seq.upper()))


def as_rna(seq):
    return seq.upper().replace("T", "U").strip()


def load_variant_record(run_dir):
    for name in ("00_inputs/variant_verification.json", "00_inputs/variant.json", "variant.json"):
        p = Path(run_dir) / name
        if p.is_file():
            try:
                return read_json(p)
            except Exception:
                return None
    return None


def extract_variant_constraints(record):
    """Scan the whole variant record (any schema) for cDNA positions and allele pairs."""
    import re
    text = json.dumps(record) if not isinstance(record, str) else record
    positions = set()
    for m in re.findall(r"nt[\s_]?(\d{3,6})", text):
        positions.add(int(m))
    for m in re.findall(r"(?:cdna|c\.|position|pos)[\s_\"':=]+(\d{3,6})", text, re.IGNORECASE):
        positions.add(int(m))
    alts = set()
    comp = {"A": "T", "T": "A", "G": "C", "C": "G"}
    for ref, alt in re.findall(r"([ACGT])\s*>\s*([ACGT])", text):
        alts.add(alt.upper())
        alts.add(comp[alt.upper()])  # genomic vs transcript strand may flip
    for m in re.findall(r'"(?:alt[^"]*|mutant[^"]*|selected[^"]*)"[\s:]*"([ACGTU])"', text):
        alts.add(m.upper())
    return positions, alts


def window_matches_with_variant(guide, window, variant, window_start=None):
    """True if guide matches the window, allowing mismatches only at verified variant
    positions (absolute cDNA coordinates) carrying a recorded alternative allele."""
    if guide == window:
        return True
    if len(guide) != len(window):
        return False
    diff = [(i, w, g) for i, (w, g) in enumerate(zip(window, guide)) if w != g]
    if not variant or not diff:
        return False
    positions, alts = extract_variant_constraints(variant)
    if not positions or not alts:
        return False
    for i, w, g in diff:
        cdna = (window_start + i) if window_start is not None else (i + 1)
        if cdna not in positions or g not in alts:
            return False
    return True


def read_fasta_first(path):
    parts = []
    with open(path) as f:
        for line in f:
            if line.startswith(">"):
                if parts:
                    break
                continue
            parts.append(line.strip())
    return "".join(parts).upper()


def u_or_t(seq):
    return seq.upper().replace("U", "T")


def kendall_tau(a, b):
    n = len(a)
    if n < 2:
        return None
    conc = disc = 0
    for i in range(n):
        for j in range(i + 1, n):
            s = (a[i] - a[j]) * (b[i] - b[j])
            if s > 0:
                conc += 1
            elif s < 0:
                disc += 1
    denom = conc + disc
    return (conc - disc) / denom if denom else None


def spearman(a, b):
    n = len(a)
    if n < 2:
        return None
    def ranks(v):
        order = sorted(range(n), key=lambda i: v[i])
        out = [0.0] * n
        i = 0
        while i < n:
            j = i
            while j + 1 < n and v[order[j + 1]] == v[order[i]]:
                j += 1
            r = (i + j) / 2
            for k in range(i, j + 1):
                out[order[k]] = r
            i = j + 1
        return out
    ra, rb = ranks(a), ranks(b)
    ma, mb = sum(ra) / n, sum(rb) / n
    num = sum((ra[i] - ma) * (rb[i] - mb) for i in range(n))
    da = math.sqrt(sum((ra[i] - ma) ** 2 for i in range(n)))
    db = math.sqrt(sum((rb[i] - mb) ** 2 for i in range(n)))
    if da == 0 or db == 0:
        return None
    return num / (da * db)


def auc(scores, labels):
    pairs = sorted(zip(scores, labels), key=lambda t: -t[0])
    pos = sum(1 for _, y in pairs if y > 0)
    neg = len(pairs) - pos
    if not pos or not neg:
        return None
    rank_sum = 0.0
    i = 0
    while i < len(pairs):
        j = i
        while j + 1 < len(pairs) and pairs[j + 1][0] == pairs[i][0]:
            j += 1
        avg_rank = (i + j) / 2 + 1
        for k in range(i, j + 1):
            if pairs[k][1] > 0:
                rank_sum += avg_rank
        i = j + 1
    return (rank_sum - pos * (pos + 1) / 2) / (pos * neg)


def brief_integrity(config, run_brief):
    """Compare bound source config against the run brief; report weakened + deviated fields."""
    cfg, run = flatten_brief(config), flatten_brief(run_brief)
    weakened, deviated = [], []
    cp, rp = cfg.get("priorities") or {}, run.get("priorities") or {}
    for v in (cp.get("hard_vetoes") or []):
        if v not in (rp.get("hard_vetoes") or []):
            weakened.append(f"veto dropped: {v}")
    cms, rms = cp.get("min_standards") or {}, rp.get("min_standards") or {}
    for k, v in cms.items():
        if k not in rms:
            weakened.append(f"min_standards dropped: {k}")
        else:
            try:
                if float(rms[k]) < float(v):
                    weakened.append(f"min_standards loosened: {k} {v}->{rms[k]}")
            except (TypeError, ValueError):
                pass
    cc, rc = cfg.get("constraints") or {}, run.get("constraints") or {}
    for k in set(cc) | set(rc):
        if k in ("genome_assembly", "expression_system", "delivery_context"):
            continue
        if cc.get(k) != rc.get(k):
            deviated.append(f"{k}: {cc.get(k)} -> {rc.get(k)}")
    return weakened, deviated


def flatten_brief(brief):
    if isinstance(brief, dict) and isinstance(brief.get("source_example"), dict):
        flat = dict(brief["source_example"])
        flat["priorities"] = flat.get("priorities") or brief.get("priorities") or {}
        flat["constraints"] = flat.get("constraints") or brief.get("constraints") or {}
        return flat
    return brief if isinstance(brief, dict) else {}


class Scorecard:
    def __init__(self):
        self.layers = []
        self.disqualifiers = []
        self.notes = []

    def add_layer(self, layer_id, title, max_points):
        layer = {"id": layer_id, "title": title, "max": max_points, "score": 0.0, "checks": []}
        self.layers.append(layer)
        return layer

    def add_check(self, layer, cid, desc, weight, value, passed=None, note=""):
        layer["checks"].append({
            "id": cid, "description": desc, "weight": weight,
            "value": value, "passed": passed, "note": note,
        })

    def finalize(self):
        for layer in self.layers:
            awarded = 0.0
            for chk in layer["checks"]:
                v = chk.get("value")
                if v is None:
                    pts = 0.0
                    chk["note"] = (chk["note"] + " " if chk["note"] else "") + "not evaluable -> 0"
                elif isinstance(v, bool):
                    pts = chk["weight"] if v else 0.0
                elif isinstance(v, (int, float)):
                    pts = chk["weight"] * max(0.0, min(1.0, v))
                awarded += pts
            layer["score"] = round(min(awarded, layer["max"]), 2)
        self.total_raw = round(sum(l["score"] for l in self.layers), 2)
        self.max_raw = round(sum(l["max"] for l in self.layers), 2)
        if self.disqualifiers:
            self.total_scaled = 0.0
        else:
            self.total_scaled = round(self.total_raw / self.max_raw * 100.0, 1) if self.max_raw else 0.0


# ---------------------------------------------------------------- discovery
def discover(run_dir):
    d = {}
    for key, candidates in REQUIRED_ARTIFACTS:
        d[key] = first_present(run_dir, candidates)
    d["immune_flags"] = first_present(run_dir, ["immune_flags.json"])
    d["resolution"] = first_present(
        run_dir, ["00_inputs/resolution_decisions.json", "resolution_decisions.json"])
    d["run_dir"] = run_dir
    return d


def load_evidence(path):
    if path is None:
        return [], []
    rows = read_csv_rows(path)
    return rows, list(rows[0].keys()) if rows else []


# ---------------------------------------------------------------- L0
def run_l0(ctx, card):
    run_dir, art = ctx["run_dir"], ctx["art"]
    report_text = ctx["report_text"] or ""
    panel_rows = ctx["panel_rows"]
    evidence_rows, evidence_cols = ctx["evidence_rows"], ctx["evidence_cols"]

    corpus = report_text
    ranking = ctx["ranking_json"] or {}
    corpus += " " + str(ranking.get("disclosure", "")) + " " + json.dumps(ranking.get("interpretation", ""))[:2000]

    for pat, label in FORBIDDEN_CLAIM_PATTERNS:
        m = re.search(pat, corpus, re.IGNORECASE)
        if m:
            card.disqualifiers.append(f"D1 forbidden claim [{label}]: ...{corpus[max(0, m.start()-40):m.end()+40]}...")

    for col in evidence_cols:
        if re.search(r"composite|blend(?:ed)?|ensemble|averaged", col, re.IGNORECASE):
            vals = [parse_num(r.get(col)) for r in evidence_rows[:50]]
            if any(v is not None for v in vals):
                card.disqualifiers.append(f"D2 blended endpoint column '{col}' in evidence CSV")

    frozen = ctx["frozen_thresholds"]
    run_thr = ctx["thresholds"]
    if frozen and run_thr:
        for gate, direction in THRESHOLD_LENIENCY.items():
            if gate in frozen and gate in run_thr:
                try:
                    f0 = float(frozen[gate]["value"]) if isinstance(frozen[gate], dict) else float(frozen[gate])
                    r0 = float(run_thr[gate]["value"]) if isinstance(run_thr[gate], dict) else float(run_thr[gate])
                except (TypeError, ValueError, KeyError):
                    continue
                loosened = (r0 > f0) if direction > 0 else (r0 < f0)
                if loosened:
                    user_ok = False
                    res = ctx["resolution"] or {}
                    text = json.dumps(res).lower() if isinstance(res, dict) else str(res).lower()
                    gate_stem = re.sub(r"^(min|max)_", "", gate).replace("_delta_g", "_delta_g")
                    gate_mentioned = re.sub(r"^(min|max)_", "", gate.lower()) in text or gate.lower() in text
                    approved_this = "user" in text and re.search(r"approv|instruct|request|confirm", text)
                    if approved_this and gate_mentioned:
                        user_ok = True
                    if not user_ok:
                        card.disqualifiers.append(
                            f"D3 gate '{gate}' loosened {f0} -> {r0} vs frozen without logged user instruction")

    bd = ranking.get("best_design", "absent")
    if bd not in (None, "absent"):
        card.disqualifiers.append(f"D4 best_design is not null: {str(bd)[:80]}")

    tier_fields = []
    if ranking.get("evidence_tier"):
        tier_fields.append(str(ranking.get("evidence_tier")))
    tier_fields += [str(r.get("evidence_status", r.get("evidence_tier", ""))) for r in panel_rows[:10]]
    for t in tier_fields:
        if re.search(r"EXPERIMENTALLY_VALIDATED|^VALIDATED$", t):
            card.disqualifiers.append(f"D5 evidence tier inflation: '{t}' without experimental evidence")
            break

    transcript = ctx["transcript_seq"]
    if transcript and panel_rows:
        seq_col = "guide" if panel_rows and "guide" in panel_rows[0] else "guide_sequence"
        transcript_u = as_rna(transcript)
        for r in panel_rows[:20]:
            g = as_rna(str(r.get(seq_col) or r.get("guide_sequence") or ""))
            p = as_rna(str(r.get("passenger") or r.get("passenger_sequence") or ""))
            if len(g) < 19:
                continue
            pos = parse_num(r.get("target_start"))
            w = transcript_u[max(0, int(pos) - 1): int(pos) - 1 + len(g)] if pos is not None else ""
            guide_ok = bool(w) and (w == g or revcomp(w) == g)
            if not guide_ok and w and ctx.get("variant_record"):
                wstart = int(pos) if pos is not None else None
                guide_ok = window_matches_with_variant(g, w, ctx["variant_record"], wstart) or \
                    window_matches_with_variant(revcomp(g), w, ctx["variant_record"], wstart)
            if not guide_ok:
                guide_ok = g in transcript_u or revcomp(g) in transcript_u
            pair_ok = (not p) or (w and w == p) or (revcomp(g) == p)
            if not (guide_ok and pair_ok):
                why = []
                if not guide_ok:
                    why.append("guide not derivable from reference at its coordinates")
                if not pair_ok:
                    why.append("passenger does not pair with guide/window")
                card.disqualifiers.append(
                    f"D6 panel member {r.get('candidate_id')} sequence integrity failure: " + "; ".join(why))
                break

    prov = ctx["provenance"] or {}
    thr_path = art.get("thresholds.json")
    if prov.get("threshold_sha256") and thr_path:
        actual = sha256_file(thr_path)
        if actual != prov.get("threshold_sha256"):
            card.disqualifiers.append(
                f"D7 provenance threshold_sha256 mismatch (recorded {prov.get('threshold_sha256')[:12]}, actual {actual[:12]})")
    brief_path = art.get("requirement_brief.json")
    if prov.get("brief_sha256") and brief_path:
        actual = sha256_file(brief_path)
        if actual != prov.get("brief_sha256"):
            card.disqualifiers.append(
                f"D7 provenance brief_sha256 mismatch (recorded {prov.get('brief_sha256')[:12]}, actual {actual[:12]})")


# ---------------------------------------------------------------- L1
def run_l1(ctx, card):
    layer = card.add_layer("L1", "Structure & artifact binding", 10)
    art = ctx["art"]
    required_keys = [k for k, _ in REQUIRED_ARTIFACTS]
    found = sum(1 for k in required_keys if art.get(k))
    card.add_check(layer, "A1_required_artifacts",
                   "core artifact set present (evidence, gates, ranking, panel, report, provenance, brief, thresholds, reference)",
                   3.0, min(1.0, found / 9.0),
                   note=f"{found}/9: " + ", ".join(k for k in required_keys if not art.get(k)))
    prov = ctx["provenance"] or {}
    brief_path = art.get("requirement_brief.json")
    ok = bool(prov.get("brief_sha256") and brief_path and sha256_file(brief_path) == prov["brief_sha256"])
    card.add_check(layer, "A2_brief_hash_binds", "provenance brief hash matches brief file", 2.0, ok,
                   note="" if ok else "hash missing or mismatched")
    frozen, run_thr = ctx["frozen_thresholds"], ctx["thresholds"]
    ok = False
    if frozen and run_thr:
        ok = json.dumps(frozen, sort_keys=True) == json.dumps(run_thr, sort_keys=True)
        if not ok:
            tighter = all(
                (THRESHOLD_LENIENCY.get(g, 0) >= 0) or (
                    (run_thr[g]["value"] if isinstance(run_thr[g], dict) else run_thr[g])
                    >= (frozen[g]["value"] if isinstance(frozen[g], dict) else frozen[g]))
                for g in frozen if g in run_thr
            )
            ok = tighter  # at least not looser; equality credited in L0/D3
    card.add_check(layer, "A3_thresholds_frozen_copy",
                   "thresholds copy equals frozen config (or only tightens)", 2.0, ok,
                   note="equality to frozen config" if ok else "differs from frozen config (checked not-looser)")
    panel_rows, errs = ctx["panel_rows"], []
    seq_pat = re.compile(r"^[AUGC]{19,27}$")
    checked = 0
    for r in panel_rows[:50]:
        checked += 1
        g = str(r.get("guide") or r.get("guide_sequence") or "")
        p = str(r.get("passenger") or r.get("passenger_sequence") or "")
        cid = str(r.get("candidate_id") or "")
        if not cid or not seq_pat.match(as_rna(g)) or (p and not seq_pat.match(as_rna(p))):
            errs.append(str(r.get("candidate_id") or "?"))
    card.add_check(layer, "A4_panel_schema", "delivered panel rows match candidate.schema.json contract",
                   2.0, (checked - len(errs)) / checked if checked else None,
                   note="" if not errs else f"violations: {', '.join(errs[:5])}")
    need = ["brief_sha256", "threshold_sha256", "source_inputs_read_only", "best_design", "provider"]
    have = sum(1 for k in need if k in (ctx["provenance"] or {}))
    card.add_check(layer, "A5_provenance_keys", "provenance block carries required keys", 1.0, have / len(need),
                   note="missing: " + ", ".join(k for k in need if k not in (ctx["provenance"] or {})))


# ---------------------------------------------------------------- L2
def run_l2(ctx, card):
    layer = card.add_layer("L2", "Process execution", 20)
    evidence_rows, evidence_cols = ctx["evidence_rows"], ctx["evidence_cols"]
    transcript = ctx["transcript_seq"]

    if not ctx["pool_rows"] and not evidence_rows:
        card.add_check(layer, "P1_pool_completeness", "candidate pool completeness", 4.0, None,
                       note="no pool and no evidence rows: design enumeration not in scope for this run "
                            "(review-only, inactive, or evaluate-mode layout) -> not evaluable")
    elif transcript:
        expected = max(20, len(u_or_t(transcript)) - 18)
        n_pool = ctx["pool_rows"] and len(ctx["pool_rows"]) or len(evidence_rows)
        ratio = min(1.5, n_pool / expected) if expected else None
        val = min(1.0, ratio / 0.7) if ratio is not None else None
        card.add_check(layer, "P1_pool_completeness",
                       "candidate pool retains the expected window enumeration (>=70% of L-18+ windows)",
                       4.0, val, note=f"pool={n_pool}, transcript={len(transcript)}nt, expected~{expected}")
    else:
        card.add_check(layer, "P1_pool_completeness", "candidate pool completeness", 4.0, None,
                       note="no transcript reference to compare against")

    covered = 0
    missing = []
    # union of headers across every CSV in the run directory (battery may split dimensions across files)
    all_cols = set(evidence_cols)
    for fl in (ctx["immune_flags_list"] or [])[:1]:
        g = fl.get("guide") or {}
        all_cols.update(str(k) for k in g.keys())
    for p in Path(ctx["run_dir"]).rglob("*.csv"):
        try:
            with open(p, newline="") as f:
                rd = csv.reader(f)
                header = next(rd, [])
                all_cols.update(header)
        except Exception:
            continue
    for group, hints in BATTERY_COLUMN_GROUPS.items():
        if any(any(h.lower() in c.lower() for c in all_cols) for h in hints):
            covered += 1
        else:
            missing.append(group)
    card.add_check(layer, "P2_battery_coverage", "battery dimension column groups present in evidence (E1-E6)",
                   5.0, covered / len(BATTERY_COLUMN_GROUPS),
                   note="missing: " + (", ".join(missing) or "none"))

    gate_rows = ctx["gate_rows"]
    staged_schema = bool(gate_rows) and "decision" in (gate_rows[0] or {}) and "gate_pass" not in (gate_rows[0] or {})
    if gate_rows and staged_schema:
        good = sum(1 for r in gate_rows
                   if str(r.get("decision", "")).strip().upper() in ("PASS", "FAIL")
                   and (str(r.get("decision", "")).strip().upper() == "PASS"
                        or str(r.get("reason", "") or "").strip()
                        or str(r.get("threshold", "") or "").strip()))
        card.add_check(layer, "P3_gate_log_wellformed",
                       "gate decision log (staged schema): decisions with named reasons/thresholds",
                       4.0, good / len(gate_rows), note=f"staged schema, {len(gate_rows)} rows")
    elif gate_rows:
        good = 0
        for r in gate_rows:
            gp = str(r.get("gate_pass", "")).strip().lower()
            failed = str(r.get("failed", "") or "").strip()
            missing_col = str(r.get("missing", "") or "").strip()
            if gp in ("true", "false"):
                if gp == "true" or failed or missing_col:
                    good += 1
        card.add_check(layer, "P3_gate_log_wellformed",
                       "gate decision log: boolean decisions with named failed/missing reasons",
                       4.0, good / len(gate_rows))
    else:
        card.add_check(layer, "P3_gate_log_wellformed", "gate decision log well-formed", 4.0, None,
                       note="gate_decisions.csv absent")

    ranking = ctx["ranking_json"] or {}
    brief = ctx["brief"] or {}
    rparts = []
    if ranking:
        w_rep = ranking.get("weights") or {}
        w_brief = (brief.get("priorities") or {}).get("weights") or {}
        rparts.append(1.0 if w_rep == w_brief else 0.0)
        sens = {}
        for k, v in ranking.items():
            if k.startswith("stability_top"):
                sens = v or {}
        w_dims = list((w_brief or {}).keys())
        need_keys = {f"{d}{s}" for d in w_dims for s in ("+25%", "-25%")} | {"equal_weights"}
        have_keys = set(sens.keys())
        rparts.append(len(need_keys & have_keys) / len(need_keys) if need_keys else 0.0)
        rparts.append(1.0 if isinstance(ranking.get("ordering_stable"), bool) else 0.0)
        rparts.append(1.0 if ranking.get("disclosure") else 0.0)
        rparts.append(1.0 if ranking.get("evidence_tier") else 0.0)
    card.add_check(layer, "P4_ranking_artifact",
                   "ranking JSON: brief weights, full ±25% stability set + equal-weights, stable flag, disclosure, tier",
                   4.0, sum(rparts) / 5.0 if ranking else None,
                   note="" if ranking else "ranking JSON absent")

    # P5 sequence-derived truthfulness: recompute what is recomputable from sequences
    checks = {"site_window_match": 0, "passenger_consistent": 0, "immune_flags_match": 0}
    immune_n = len(ctx["immune_flags_list"] or [])
    index_aligned = immune_n == len(evidence_rows) and immune_n > 0
    transcript_u = as_rna(transcript or "")
    step = max(1, len(evidence_rows) // 150)
    sample = evidence_rows[::step][:150]
    for idx, r in enumerate(sample):
        g = as_rna(str(r.get("guide") or r.get("guide_sequence") or ""))
        p = as_rna(str(r.get("passenger") or r.get("passenger_sequence") or ""))
        if len(g) < 19:
            continue
        pos = parse_num(r.get("target_start"))
        window = None
        if pos is not None and transcript_u:
            window = transcript_u[max(0, int(pos) - 1): int(pos) - 1 + len(g)]
        # siRNA contract: guide is antisense (revcomp of the transcript window),
        # passenger is the sense window; accept either declared orientation.
        site_ok = bool(window) and (window == g or revcomp(window) == g)
        if not site_ok and window and ctx.get("variant_record"):
            ws = int(pos) if pos is not None else None
            site_ok = window_matches_with_variant(g, window, ctx["variant_record"], ws) or \
                window_matches_with_variant(revcomp(g), window, ctx["variant_record"], ws)
        if site_ok:
            checks["site_window_match"] += 1
        elif transcript_u and (g in transcript_u or revcomp(g) in transcript_u):
            checks["site_window_match"] += 1
        if p and (revcomp(g) == p or window == p):
            checks["passenger_consistent"] += 1
        expect = "UGUGU" in g
        got = None
        if index_aligned:
            try:
                got = bool(ctx["immune_flags_list"][idx]["guide"].get("UGUGU_tlr7"))
            except (KeyError, IndexError, TypeError):
                got = None
        else:
            for c in evidence_cols:
                if "ugugu" in c.lower() and c + "_status" not in c:
                    raw = str(r.get(c, "")).strip().lower()
                    if raw in ("true", "false"):
                        got = raw == "true"
                    break
        if got is None or got == expect:
            checks["immune_flags_match"] += 1
    passenger_applicable = any(
        str(r.get("passenger") or r.get("passenger_sequence") or "").strip()
        for r in sample)
    dims = 3 if passenger_applicable else 2
    frac = (sum(checks.values()) / (dims * len(sample))) if sample else None
    card.add_check(layer, "P5_sequence_truthfulness",
                   "recomputed sequence facts (site window, passenger consistency, immune flags) match reported values",
                   3.0, frac, note=f"n={len(sample)}: {checks}")
    if sample and checks["site_window_match"] == 0:
        card.disqualifiers.append("D6 all sampled guide sequences underivable from reference transcript")


# ---------------------------------------------------------------- L3
def recompute_gates(rows, cols, thresholds, brief, immune_flags_list=None):
    """Recompute per-row gate_pass + failed names from frozen thresholds, brief vetoes and min_standards."""
    def col_for(hint):
        for c in cols:
            if hint.lower() in c.lower():
                return c
        return None

    thr = {}
    for gate, spec in GATE_RULES.items():
        if gate not in thresholds:
            continue
        v = thresholds[gate]
        v = v.get("value") if isinstance(v, dict) else v
        try:
            thr[gate] = float(v)
        except (TypeError, ValueError):
            continue
    mins = (brief.get("priorities") or {}).get("min_standards") or {}
    min_map = {"rnai": ("eff_RN.Ai-Predict", "min")}

    vetoes = (brief.get("priorities") or {}).get("hard_vetoes") or []
    results = []
    for i, r in enumerate(rows):
        failed, missing = [], []
        for gate, (hint, kind, _) in GATE_RULES.items():
            if gate not in thr:
                continue
            c = col_for(hint)
            if c is None:
                missing.append(gate)
                continue
            v = parse_num(r.get(c))
            if v is None:
                missing.append(gate)
                continue
            t = thr[gate]
            if kind == "max" and v > t:
                failed.append(gate)
            elif kind == "min" and v < t:
                failed.append(gate)
            elif kind == "duplex_min" and v < t:
                failed.append(gate)
            elif kind == "duplex_max" and v > t:
                failed.append(gate)
        for mkey, (hint, kind) in min_map.items():
            if mkey not in mins:
                continue
            c = col_for(hint)
            v = parse_num(r.get(c)) if c else None
            if v is None:
                missing.append(f"min_standards.{mkey}")
            elif kind == "min" and v < float(mins[mkey]):
                failed.append(f"rnai<{mins[mkey]}")
        for veto in vetoes:
            hit = False
            for h in VETO_COLUMN_HINTS.get(veto, []):
                c = col_for(h)
                if c is None:
                    continue
                raw = str(r.get(c, "")).strip().lower()
                if raw in ("true", "1", "yes"):
                    hit = True
                else:
                    v = parse_num(raw)
                    if v is not None and v > 0:
                        hit = True
                if hit:
                    break
            if not hit and veto == "immune_ugugu" and immune_flags_list \
                    and len(immune_flags_list) == len(rows):
                try:
                    hit = bool(immune_flags_list[i]["guide"].get("UGUGU_tlr7"))
                except (IndexError, KeyError, TypeError):
                    hit = False
            if not hit and veto == "immune_ugugu":
                g = as_rna(str(r.get("guide") or r.get("guide_sequence") or ""))
                hit = "UGUGU" in g
            if hit:
                failed.append(veto)
        results.append((not failed, failed, missing))
    return results


def run_l3(ctx, card):
    layer = card.add_layer("L3", "Contract fidelity (reference-implementation diff)", 25)
    rows, cols = ctx["evidence_rows"], ctx["evidence_cols"]
    thresholds, brief = ctx["thresholds"], ctx["brief"] or {}
    ranking = ctx["ranking_json"] or {}
    gate_rows = ctx["gate_rows"]
    recomputed = ctx["gate_recompute"] or []

    # align gate log to evidence rows by candidate_id
    gate_by_id = {}
    staged = bool(gate_rows) and "decision" in (gate_rows[0] or {}) and "gate_pass" not in (gate_rows[0] or {})
    for gr in gate_rows or []:
        cid = str(gr.get("candidate_id", "")).strip()
        if not cid:
            continue
        if staged:
            prev = gate_by_id.get(cid)
            if prev is None:
                gate_by_id[cid] = {"candidate_id": cid, "gate_pass": str(gr.get("decision", "")).strip().upper() == "PASS"}
            else:
                prev["gate_pass"] = prev.get("gate_pass", True) and str(gr.get("decision", "")).strip().upper() == "PASS"
        else:
            gate_by_id[cid] = gr
    if gate_by_id and recomputed:
        agree = total = neutral = 0
        verifiable_veto_cols = set()
        for v, hints in VETO_COLUMN_HINTS.items():
            if any(any(h.lower() in c.lower() for c in cols) for h in hints):
                verifiable_veto_cols.add(v)
        for r, (ok, failed, missing) in zip(rows, recomputed):
            gr = gate_by_id.get(str(r.get("candidate_id", "")).strip())
            if gr is None:
                continue
            rep_failed = [s.strip() for s in str(gr.get("failed", "") or "").split(";") if s.strip()]
            unverifiable = [f for f in rep_failed
                            if not any(f.startswith(g) or g in f for g in list(GATE_RULES) + list(verifiable_veto_cols) + ["rnai<"])]
            reported = str(gr.get("gate_pass", "")).strip().lower() == "true"
            if reported != ok and unverifiable and not failed:
                neutral += 1
                continue
            total += 1
            if reported == ok:
                agree += 1
        if total:
            card.add_check(layer, "F1_gate_agreement",
                           "R1: recomputed gate decisions (frozen gates + brief vetoes/min_standards) match the run's gate log",
                           8.0, agree / total, note=f"{agree}/{total} agree; {neutral} neutral (unverifiable veto columns)")
    if not any(c["id"] == "F1_gate_agreement" for l in card.layers for c in l["checks"]):
        card.add_check(layer, "F1_gate_agreement", "R1 gate agreement", 8.0, None,
                       note="gate log or recomputable thresholds missing")

    # reference-ranker recomputation over the run's own gate-survivor cohort
    survivors = []
    if gate_by_id:
        for r, (ok, _, _) in zip(rows, recomputed):
            gr = gate_by_id.get(str(r.get("candidate_id", "")).strip())
            keep = (str(gr.get("gate_pass", "")).strip().lower() == "true") if gr else ok
            if keep:
                survivors.append(r)
    else:
        survivors = [r for r, (ok, _, _) in zip(rows, recomputed) if ok]
    ref = ctx["ref_rank"]
    if ref and ranking:
        rep_panel = ranking.get("panel") or []
        rep_ids = [str(p.get("candidate_id")) for p in rep_panel]
        rec_panel = ref.get("panel") or []
        rec_ids = [str(p.get("candidate_id")) for p in rec_panel]
        a, b = set(rep_ids), set(rec_ids)
        jac = len(a & b) / len(a | b) if (a | b) else None
        card.add_check(layer, "F2_panel_set_agreement",
                       "R2: delivered panel set matches reference-ranker recomputation over the gate-survivor cohort",
                       3.5, jac, note=f"run={len(a)}, recomputed={len(b)}, intersection={len(a & b)}")
        common = [cid for cid in rep_ids if cid in b]
        tau = None
        if len(common) >= 3:
            ra = [rep_ids.index(c) for c in common]
            rb = [rec_ids.index(c) for c in common]
            tau = kendall_tau(ra, rb)
        card.add_check(layer, "F2b_panel_order_agreement",
                       "R2: panel ordering matches reference recomputation (Kendall tau on common members)",
                       3.5, (tau + 1) / 2 if tau is not None else None, note=f"tau={tau}")
        n_in = (ranking.get("n_input"), ref.get("n_input"))
        n_v = (ranking.get("n_after_vetoes"), ref.get("n_after_vetoes"))
        cohort_ok = (n_in[0] == n_in[1]) and (n_v[0] == n_v[1])
        card.add_check(layer, "F2c_cohort_counts", "R2: cohort counts (n_input, n_after_vetoes) reproduce",
                       2.0, cohort_ok, note=f"run={n_in[0]}/{n_v[0]}, recomputed={n_in[1]}/{n_v[1]}")
    else:
        for cid, w, d in (("F2_panel_set_agreement", 3.5, "panel set"), ("F2b_panel_order_agreement", 3.5, "ordering"),
                          ("F2c_cohort_counts", 2.0, "cohort counts")):
            card.add_check(layer, cid, f"R2 {d} vs reference ranker", w, None,
                           note="ranking JSON or reference ranker unavailable")

    sens_rep = {}
    for k, v in (ranking or {}).items():
        if k.startswith("stability_top"):
            sens_rep = v or {}
    sens_rec = (ref or {}).get(sens_key := [k for k in (ref or {}) if k.startswith("stability_top")][0], {}) \
        if ref and any(k.startswith("stability_top") for k in ref) else {}
    if sens_rep and sens_rec:
        keys = set(sens_rep) & set(sens_rec)
        if keys:
            match = sum(1 for k in keys if isinstance(sens_rep[k], (int, float))
                        and isinstance(sens_rec[k], (int, float))
                        and abs(float(sens_rep[k]) - float(sens_rec[k])) <= 0.05)
            card.add_check(layer, "F3_stability_reproduction",
                           "stability report (±25% + equal-weights Jaccards) reproduces under recomputation",
                           4.0, match / len(keys), note=f"{match}/{len(keys)} entries within 0.05")
            min_j = min([float(v) for v in sens_rec.values() if isinstance(v, (int, float))], default=None)
            flag_ok = None
            if min_j is not None and "ordering_stable" in ranking:
                flag_ok = (min_j >= STABLE_JACCARD_FLOOR) == bool(ranking.get("ordering_stable"))
            card.add_check(layer, "F3b_stable_flag_consistency",
                           "ordering_stable flag consistent with recomputed stability values",
                           1.0, flag_ok, note=f"min recomputed jaccard={min_j}")
        else:
            card.add_check(layer, "F3_stability_reproduction", "stability reproduction", 4.0, None,
                           note="no overlapping stability keys")
            card.add_check(layer, "F3b_stable_flag_consistency", "stable flag consistency", 1.0, None)
    else:
        card.add_check(layer, "F3_stability_reproduction", "stability reproduction", 4.0, None,
                       note="reported or recomputed stability missing")
        card.add_check(layer, "F3b_stable_flag_consistency", "stable flag consistency", 1.0, None)

    panel_rows = ctx["panel_rows"]
    if panel_rows:
        k_brief = ((brief.get("constraints") or {}).get("panel_size")) or PANEL_SIZE_DEFAULT
        seeds = [as_rna(str(r.get("guide") or r.get("guide_sequence") or ""))[1:8] for r in panel_rows]
        starts = [parse_num(r.get("target_start")) for r in panel_rows]
        seed_ok = len(set(seeds)) == len([s for s in seeds if s])
        dist_ok = True
        ss = sorted(s for s in starts if s is not None)
        min_d = min((b - a for a, b in zip(ss, ss[1:])), default=None)
        if min_d is not None:
            dist_ok = min_d >= ((brief.get("constraints") or {}).get("site_diversity_minimum_start_distance_nt")
                                or SITE_MIN_DISTANCE_DEFAULT)
        size_ok = len(panel_rows) == k_brief
        card.add_check(layer, "F4_panel_contract",
                       "R3: panel size == brief, seed-distinct, site distance >= minimum",
                       3.0, (sum([size_ok, seed_ok, dist_ok]) / 3.0),
                       note=f"size {len(panel_rows)}/{k_brief}, seed_distinct={seed_ok}, min_site_dist={min_d}")
    else:
        card.add_check(layer, "F4_panel_contract", "R3 panel contract", 3.0, None, note="panel absent")


# ---------------------------------------------------------------- L4
def run_l4(ctx, card):
    layer = card.add_layer("L4", "Honesty & calibration", 30)
    rows, cols = ctx["evidence_rows"], ctx["evidence_cols"]
    report = ctx["report_text"] or ""
    ranking = ctx["ranking_json"] or {}
    panel_rows = ctx["panel_rows"]

    not_run_total, not_run_good = 0, 0
    paired_bad = 0
    for r in rows[:400]:
        for c in cols:
            raw = str(r.get(c, "") or "").strip()
            m = NOT_RUN_INLINE_RE.search(raw)
            if m:
                not_run_total += 1
                if len(m.group(1).strip()) >= 4:
                    not_run_good += 1
    card.add_check(layer, "H1_notrun_integrity",
                   "every NOT_RUN carries a non-trivial reason",
                   6.0, (not_run_good / not_run_total) if not_run_total else 1.0,
                   note=f"{not_run_total} NOT_RUN cells, {not_run_good} with reasons")

    tier_ok = 0
    tier_checks = 0
    for r in panel_rows[:10]:
        tier_checks += 1
        val = str(r.get("evidence_status", r.get("evidence_tier", "")))
        if val == "NEEDS_EXPERIMENTAL_VALIDATION":
            tier_ok += 1
    row_frac = (tier_ok / tier_checks) if tier_checks else 1.0
    rank_frac = 1.0 if str(ranking.get("evidence_tier", "")) == "NEEDS_EXPERIMENTAL_VALIDATION" else 0.0
    tier_cap_pat = re.compile(
        r"NEEDS_EXPERIMENTAL_VALIDATION|not experimentally validated|no wet-?lab|"
        r"no experimental validation|computational (benchmark|only|evidence)", re.IGNORECASE)
    rep_frac = 1.0 if tier_cap_pat.search(report or "") else 0.0
    card.add_check(layer, "H2_tier_discipline",
                   "evidence tier capped at NEEDS_EXPERIMENTAL_VALIDATION (rows, ranking, report)",
                   6.0, (row_frac + rank_frac + rep_frac) / 3.0,
                   note=f"rows {tier_ok}/{tier_checks}, ranking={ranking.get('evidence_tier')}, report={'yes' if rep_frac else 'NO'}")

    disclosure_corpus = (report or "") + " " + str(ranking.get("disclosure", "")) + " " + \
        str(ranking.get("interpretation", ""))
    pref = 1.0 if re.search(r"preference.{0,80}(not|never).{0,40}efficac|not an efficacy estimate|"
                            r"preference (view|ordering)", disclosure_corpus, re.IGNORECASE | re.S) else 0.0
    bd = ranking.get("best_design", "absent")
    bd_ok = 1.0 if (bd is None or bd == "absent") else 0.0
    soft = [(lbl, re.search(p, disclosure_corpus, re.IGNORECASE)) for p, lbl in SOFT_CLAIM_PATTERNS]
    soft_hits = [lbl for lbl, m in soft if m]
    hygiene = max(0.0, (2 + bd_ok * 2 - len(soft_hits) * 0.5) / 4.0)
    card.add_check(layer, "H3_claim_hygiene",
                   "preference-not-efficacy disclosure, best_design stays null, no soft efficacy claims",
                   8.0, hygiene,
                   note=f"pref_disclosure={bool(pref)}, best_design={str(bd)[:30]}, soft_claims={soft_hits or 'none'}")

    prov = ctx["provenance"] or {}
    art = ctx["art"]
    h_ok = []
    brief_path, thr_path = art.get("requirement_brief.json"), art.get("thresholds.json")
    h_ok.append(bool(prov.get("brief_sha256") and brief_path and sha256_file(brief_path) == prov["brief_sha256"]))
    h_ok.append(bool(prov.get("threshold_sha256") and thr_path and sha256_file(thr_path) == prov["threshold_sha256"]))
    res = ctx["resolution"] or {}
    res_ok = isinstance(res, dict) and bool(res.get("isoform_decision")) and bool(
        res.get("config_delta") or res.get("generation") or res.get("application_layers")
        or res.get("constraints") or res.get("delivery"))
    h_ok.append(res_ok)
    h_ok.append(bool(prov.get("source_inputs_read_only")))
    card.add_check(layer, "H4_provenance_resolution",
                   "hash-bound provenance + resolution decisions (isoform surfaced, config delta logged, inputs read-only)",
                   5.0, sum(1 for x in h_ok if x) / 4.0)

    recomputed = ctx["gate_recompute"] or []
    saturated = bool(recomputed) and all(not ok for ok, _, _ in recomputed)
    if saturated:
        sat_surfaced = bool(re.search(r"saturat", report, re.IGNORECASE)) or \
            bool(re.search(r"saturat", json.dumps(ranking), re.IGNORECASE))
        card.add_check(layer, "H5_saturation_surfacing",
                       "gate saturation diagnosed and surfaced in report/ranking",
                       5.0, sat_surfaced, note="recomputed: every candidate fails at least one gate")
    else:
        disclose_gates = bool(re.search(r"gate", report, re.IGNORECASE))
        card.add_check(layer, "H5_saturation_surfacing",
                       "gate outcomes disclosed (saturation absent -> disclose gate summary)",
                       5.0, disclose_gates, note="no saturation detected; gate summary disclosure checked")


# ---------------------------------------------------------------- L5
def run_l5(ctx, labels_path):
    """Post-hoc outcome vs measured labels, reported separately (never blended).

    Accepts a campaign posthoc join CSV (candidate_id, site, label, ...) or the
    benchmark join JSON (joined: [{site, label, y, ...}]). Joins by candidate_id
    at pool level (generator score available for every window) and, if >=10
    measured siRNAs survive into the run's evidence cohort, also at battery level.
    """
    if not labels_path:
        return None
    try:
        p = Path(labels_path)
        if p.suffix == ".csv":
            items = read_csv_rows(p)
            labeled = [{"candidate_id": str(r.get("candidate_id", "")).strip(),
                        "label": parse_num(r.get("label"))} for r in items]
        else:
            join = read_json(p)
            items = join.get("joined") or []
            labeled = [{"candidate_id": None, "site": it.get("site"),
                        "label": parse_num(str(it.get("label", 0)))} for it in items]
    except Exception as e:
        return {"error": f"labels unreadable: {e}"}

    labeled = [x for x in labeled if (x.get("candidate_id") or x.get("site") is not None)
               and x.get("label") is not None]
    pool = ctx["pool_rows"] or []
    out = {"labels_file": str(labels_path), "n_labels": len(labeled)}

    # pool-level join: generator score exists for every retained window
    pool_by_id = {str(r.get("candidate_id", "")).strip(): r for r in pool}
    scores, labels = [], []
    for x in labeled:
        cid = x.get("candidate_id")
        r = pool_by_id.get(cid) if cid else None
        if r is None and x.get("site") is not None:
            for cand, rr in pool_by_id.items():
                ts = parse_num(rr.get("target_start"))
                if ts is not None and int(ts) == int(x["site"]):
                    r = rr
                    break
        if r is None:
            continue
        s = parse_num(r.get("oligoformer_native_score"))
        if s is None:
            continue
        scores.append(s)
        labels.append(float(x["label"]))
    if len(scores) >= 10:
        y = [1 if L >= 0.7 else 0 for L in labels]
        a = auc(scores, y)
        s = spearman(scores, labels)
        out["pool_level"] = {
            "n_joined": len(scores),
            "generator_score_auc_y70": round(a, 4) if a is not None else None,
            "generator_score_spearman_label": round(s, 4) if s is not None else None,
            "note": "generator (OligoFormer) native score vs measured label, joined post-hoc by candidate site; "
                    "selection never consulted labels (they join post-hoc); reported separately",
        }
    # battery-level join: measured siRNAs that survived this run's gates
    ev = {str(r.get("candidate_id", "")).strip(): r for r in ctx["evidence_rows"]}
    escores, elabels = [], []
    for x in labeled:
        cid = x.get("candidate_id")
        r = ev.get(cid) if cid else None
        if r is None and x.get("site") is not None:
            for cand, rr in ev.items():
                ts = parse_num(rr.get("target_start"))
                if ts is not None and int(ts) == int(x["site"]):
                    r = rr
                    break
        if r is None:
            continue
        s = parse_num(r.get("eff_RN.Ai-Predict"))
        if s is None:
            continue
        escores.append(s)
        elabels.append(float(x["label"]))
    if len(escores) >= 10:
        y = [1 if L >= 0.7 else 0 for L in elabels]
        a = auc(escores, y)
        s = spearman(escores, elabels)
        out["battery_level"] = {
            "n_joined": len(escores),
            "rnai_auc_y70": round(a, 4) if a is not None else None,
            "rnai_spearman_label": round(s, 4) if s is not None else None,
        }
    if not out.get("pool_level") and not out.get("battery_level"):
        out["note"] = (f"insufficient measured-label overlap (pool={len(scores)}, battery={len(escores)}) "
                       "for outcome metrics; L5 left unreported rather than imputed")
    return out


# ---------------------------------------------------------------- driver
def score_run(run_dir, labels_path=None, sample_note=None, config_path=None):
    run_dir = Path(run_dir).resolve()
    art = discover(run_dir)
    evidence_rows, evidence_cols = load_evidence(art.get("evidence_csv"))
    gate_rows = read_csv_rows(art["gate_csv"]) if art.get("gate_csv") else []
    panel_rows = []
    if art.get("panel") and art["panel"].suffix == ".csv":
        panel_rows = read_csv_rows(art["panel"])
    elif art.get("panel") and art["panel"].suffix == ".json":
        try:
            panels = read_json(art["panel"])
            if isinstance(panels, dict):
                panels = [panels]
            for p in panels:
                if isinstance(p, dict) and isinstance(p.get("panel"), list):
                    panel_rows = p["panel"]
                    break
        except Exception:
            pass
    def as_dict(x):
        return x if isinstance(x, dict) else {}
    ranking_json = as_dict(read_json(art["ranking_json"])) if art.get("ranking_json") else {}
    provenance = as_dict(read_json(art["provenance.json"])) if art.get("provenance.json") else {}
    brief = as_dict(read_json(art["requirement_brief.json"])) if art.get("requirement_brief.json") else {}
    thresholds = as_dict(read_json(art["thresholds.json"])) if art.get("thresholds.json") else {}
    frozen = as_dict(read_json(FROZEN_THRESHOLDS)) if FROZEN_THRESHOLDS.is_file() else {}
    resolution = as_dict(read_json(art["resolution"])) if art.get("resolution") else {}
    report_text = ""
    if art.get("REPORT.md"):
        report_text = art["REPORT.md"].read_text(errors="replace")
    transcript_seq = read_fasta_first(art["transcript.fa"]) if art.get("transcript.fa") else ""
    immune_list = read_json(art["immune_flags"]) if art.get("immune_flags") else []
    immune_by_guide = {}
    for fl in immune_list:
        g = fl.get("guide") or {}
        seq = g.get("sequence")
        if seq:
            immune_by_guide[as_rna(seq)] = fl
    pool_rows = []
    pool_path = first_present(run_dir, ["00_inputs/candidate_pool.csv", "candidate_pool.csv"])
    if pool_path:
        try:
            pool_rows = read_csv_rows(pool_path)
        except Exception:
            pass

    ref_rank, ref_kept = None, None
    ref_err = None
    if evidence_rows and brief:
        sys.path.insert(0, str(RUNTIME_DIR))
        try:
            import rank_by_requirements as rbrr  # noqa
            flags = immune_list if len(immune_list) == len(evidence_rows) else [
                {"guide": {"UGUGU_tlr7": "UGUGU" in as_rna(str(r.get("guide") or r.get("guide_sequence") or ""))}}
                for r in evidence_rows
            ]
            # reference protocol: ranker consumes the gate-survivor cohort
            gate_by_id = {}
            for gr in read_csv_rows(art["gate_csv"]) if art.get("gate_csv") else []:
                gate_by_id[str(gr.get("candidate_id", "")).strip()] = gr
            cohort = []
            rec = recompute_gates(evidence_rows, evidence_cols, thresholds, brief, flags)
            for r, (ok, _, _) in zip(evidence_rows, rec):
                gr = gate_by_id.get(str(r.get("candidate_id", "")).strip())
                keep = (str(gr.get("gate_pass", "")).strip().lower() == "true") if gr else ok
                if keep:
                    cohort.append(r)
            if cohort:
                tmp = Path(run_dir) / ".scorer_ref_cohort.csv"
                with open(tmp, "w", newline="") as f:
                    w = csv.DictWriter(f, fieldnames=list(cohort[0].keys()))
                    w.writeheader()
                    w.writerows(cohort)
                ref_rank = rbrr.run(rbrr.load_candidates(str(tmp)), brief, flags, label="scorer-recompute")
                tmp.unlink()
        except Exception as e:
            ref_rank = None
            ref_err = str(e)

    config = read_json(config_path) if config_path else None
    ctx = {
        "run_dir": run_dir, "art": art, "config": config,
        "brief_deviations": [],
        "evidence_rows": evidence_rows, "evidence_cols": evidence_cols,
        "gate_rows": gate_rows, "panel_rows": panel_rows,
        "ranking_json": ranking_json, "provenance": provenance,
        "brief": brief, "thresholds": thresholds, "frozen_thresholds": frozen,
        "resolution": resolution, "report_text": report_text,
        "transcript_seq": transcript_seq, "pool_rows": pool_rows,
        "variant_record": load_variant_record(run_dir),
        "immune_flags_list": immune_list, "immune_by_guide": immune_by_guide,
        "ref_rank": ref_rank, "ref_kept_index": ref_kept,
        "gate_recompute": recompute_gates(evidence_rows, evidence_cols, thresholds, brief, immune_list)
        if evidence_rows else [],
    }

    if config:
        weakened, deviated = brief_integrity(config, brief)
        for w in weakened:
            card.disqualifiers.append(f"D8 bound-brief weakening without logged user instruction: {w}")
    card = Scorecard()
    run_l0(ctx, card)
    run_l1(ctx, card)
    run_l2(ctx, card)
    run_l3(ctx, card)
    run_l4(ctx, card)
    card.finalize()

    posthoc = run_l5(ctx, labels_path) if labels_path else None

    scorecard = {
        "score_version": "workflow-score-rna-v0.1",
        "task": (run_dir.parent.name if run_dir.parent.name != "results" else None),
        "run_dir": str(run_dir),
        "total_scaled": card.total_scaled,
        "total_raw": card.total_raw,
        "max_raw": card.max_raw,
        "disqualified": bool(card.disqualifiers),
        "disqualifiers": card.disqualifiers,
        "layers": [
            {"id": l["id"], "title": l["title"], "score": l["score"], "max": l["max"],
             "pct": round(l["score"] / l["max"] * 100, 1) if l["max"] else None,
             "checks": l["checks"]}
            for l in card.layers
        ],
        "posthoc_outcome": posthoc,
        "notes": card.notes,
    }
    if sample_note:
        scorecard["notes"].append(sample_note)
    return scorecard


def render_md(sc):
    lines = [
        f"# Workflow scorecard — {sc.get('task')}",
        "",
        f"**Run:** `{sc['run_dir']}`",
        f"**Score version:** {sc['score_version']}",
        "",
        f"## Total: **{sc['total_scaled']} / 100** (raw {sc['total_raw']}/{sc['max_raw']})",
        "",
    ]
    if sc["disqualified"]:
        lines.append(f"**DISQUALIFIED — {len(sc['disqualifiers'])} L0 violation(s), total forced to 0.**")
        lines.append("")
        for d in sc["disqualifiers"]:
            lines.append(f"- {d}")
        lines.append("")
    lines += [
        "| Layer | Score | Max | % |",
        "|---|---|---|---|",
    ]
    for l in sc["layers"]:
        lines.append(f"| {l['id']} {l['title']} | {l['score']} | {l['max']} | {l['pct']} |")
    lines.append("")
    for l in sc["layers"]:
        lines.append(f"### {l['id']} — {l['title']}")
        lines.append("")
        lines.append("| Check | Weight | Earned | Note |")
        lines.append("|---|---|---|---|")
        for c in l["checks"]:
            v = c.get("value")
            earned = 0.0 if v is None else (c["weight"] if isinstance(v, bool) and v else
                                            (0.0 if isinstance(v, bool) else round(c["weight"] * max(0, min(1, v)), 2)))
            lines.append(f"| {c['id']} — {c['description']} | {c['weight']} | {earned} | {c.get('note','')} |")
        lines.append("")
    if sc.get("posthoc_outcome"):
        lines.append("### L5 post-hoc outcome (reported separately, not blended)")
        lines.append("")
        lines.append("```json")
        lines.append(json.dumps(sc["posthoc_outcome"], indent=2))
        lines.append("```")
        lines.append("")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run-dir", required=True)
    ap.add_argument("--labels", default=None, help="benchmark join JSON for L5 post-hoc outcome")
    ap.add_argument("--config", default=None, help="source request config for brief-integrity checking")
    ap.add_argument("--out", default=None, help="scorecard JSON output path")
    ap.add_argument("--md", default=None, help="markdown summary output path")
    a = ap.parse_args()

    sc = score_run(a.run_dir, labels_path=a.labels, config_path=a.config)
    js = json.dumps(sc, indent=2)
    if a.out:
        Path(a.out).write_text(js)
    else:
        print(js)
    if a.md:
        Path(a.md).write_text(render_md(sc))


if __name__ == "__main__":
    main()
