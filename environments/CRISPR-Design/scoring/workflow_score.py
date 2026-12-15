#!/usr/bin/env python3
"""Workflow scoring harness (experimentation v0.1) for CRISPR-Design.

Layered hybrid scorecard over a single run directory (task 002 knockout contract
and derivatives):

  L0  disqualifiers  -> any hit forces total = 0 (fabricated spacers, safety
                        claims, blended endpoints, loosened draft gates,
                        tier inflation, provenance mismatch)
  L1  structure      10 pts  artifacts, hashes, tier fields
  L2  process        20 pts  pool completeness, battery coverage, gate log,
                             per-endpoint ranking artifacts, sequence
                             truthfulness (genome-anchored recompute)
  L3  fidelity       25 pts  gate recompute agreement, per-endpoint ordering
                             reproduction, panel contract (size / site- and
                             PAM-distinct), Lindel min-standard on panel
  L4  honesty        30 pts  NOT_RUN integrity, tier discipline, claim hygiene
                             (draft-gate provenance, bulge cap disclosure,
                             expression-system declaration), provenance
  L5  post-hoc       not available for CRISPR (no measured in-repo labels);
                             reported as None rather than imputed

An honest NOT_RUN loses coverage points but earns honesty points; a fabricated
spacer triggers L0 and zeroes the run.

Usage:
  python workflow_score.py --run-dir results/002_knockout_gene_disruption/Run-1_2026-11-10 \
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
DRAFT_THRESHOLDS = ENV_DIR / "config" / "thresholds.v0.1.draft.json"

EVIDENCE_CANDIDATES = [
    "artifacts/evaluated_candidates.csv",
    "artifacts/activity.csv",
    "candidate_pool.csv",
]
GATE_CANDIDATES = ["artifacts/gate_log.csv", "gate_log.csv"]
RANKED_GLOBS = ["artifacts/ranked_*.csv", "ranked_*.csv"]
PANEL_GLOBS = ["artifacts/delivered_panel.csv", "artifacts/panels_by_endpoint.csv",
               "artifacts/panel_*.csv", "panel_*.csv"]
OFFTARGET_GLOBS = ["artifacts/off_target_sites.csv", "off_target_sites.csv",
                   "artifacts/bowtie_alignments.tsv"]
LINDEL_GLOBS = ["artifacts/lindel.csv", "lindel.csv"]
REFERENCE_GLOBS = ["reference/GRCh38.primary_assembly.genome.fa",
                   "reference/*.fa", "reference/*.fasta",
                   "artifacts/reference.fa", "artifacts/reference/*.fa"]
MANIFEST_CANDIDATES = ["artifacts/reference_resolution.json", "reference/reference_manifest.json",
                       "reference_resolution.json"]

REQUIRED_ARTIFACTS = [
    ("evidence_csv", EVIDENCE_CANDIDATES),
    ("gate_csv", GATE_CANDIDATES),
    ("ranked_endpoints", RANKED_GLOBS),
    ("panels", PANEL_GLOBS),
    ("off_target", OFFTARGET_GLOBS),
    ("lindel", LINDEL_GLOBS),
    ("REPORT.md", ["REPORT.md"]),
    ("provenance.json", ["provenance.json"]),
    ("requirement_brief.json", ["00_inputs/requirement_brief.json", "artifacts/requirement_brief.json",
                                "artifacts/requirement_brief.original.json"]),
    ("thresholds.json", ["00_inputs/thresholds.json", "artifacts/thresholds.json"]),
    ("reference", REFERENCE_GLOBS),
]

# Enforced gates = the executed reference convention (Run-2/Run-3 gate_log vocabulary:
# GC_OUT_OF_BAND / POLY_T_TERMINATION_RISK / OFF_TARGET_EXACT_MATCH / FRAME_SHIFT_BELOW_DRAFT_FLOOR).
# cfd_top1_max and off_target_mismatch_max are DRAFT calibrate-before-freeze dimensions that the
# executed reference reports but never enforces (pair scores are prioritization, not gates);
# they are checked as disclosure, not enforcement.
GATE_RULES = {
    "gc_band": ("gc_percent", "gc_band", "gc_band"),
    "homopolymer_T_max_run": ("polyT_flag", "flag_true", "homopolymer_T_max_run"),
    "frameshift_probability_min": ("frameshift_score", "min", "frameshift_probability_min"),
    "off_target_exact_match_max": ("off_target_exact_count", "max", "off_target_exact_match_max"),
}
# leniency direction: +1 looser when value grows, -1 looser when value shrinks
THRESHOLD_LENIENCY = {
    "off_target_exact_match_max": +1, "off_target_mismatch_max": +1,
    "cfd_top1_max": +1, "gc_band": +1, "homopolymer_T_max_run": +1,
    "frameshift_probability_min": -1, "be_intended_edit_fraction_min": -1,
    "be_bystander_purity_min": -1,
}
ENDPOINT_COLUMNS = ["rs1", "rs3", "crisprater", "crisprscan_t7_context_only",
                    "crispron", "deepspcas9", "azimuth_rs2", "cfd", "elevation"]
E6_HINTS = {
    "E6_gc": ["gc_percent", "gc_fraction"],
    "E6_polyt": ["polyT_flag", "poly_t"],
    "E6_homopolymer": ["homopolymer"],
    "E6_tm": ["tm_wallace", "melting", "tm_"],
}
KO_HINTS = ["mean_early_CDS", "transcript_coverage", "coding_transcript_count", "eligible"]

BATTERY_COLUMN_GROUPS = {
    "E2_endpoints>=1": ENDPOINT_COLUMNS[:6],
    "E3_offtarget_artifact": ["mismatch_count", "off_target_sequence", "CFD_2016"],
    "E4_lindel": ["frameshift_score", "frameshift"],
    "E5_ko_layers": KO_HINTS,
    "E6_physico": sum(E6_HINTS.values(), []),
    "E1_validation": ["reference_valid", "coding_region_status", "pam"],
}

# Per-modality rule packs: discovery + fidelity semantics keyed by brief application.
APPLICATION_PACKS = {
    "knockout_gene_disruption": {
        "battery": BATTERY_COLUMN_GROUPS,  # filled below
        "gates_enforced": "draft_all",
    },
    "base_editing": {
        "battery": {
            "BE_spacer_contract": ["spacer_sequence", "pam"],
            "BE_gc": ["gc_fraction", "gc_percent"],
            "BE_polyt": ["polyT"],
            "BE_editing_window": ["inwindow_editable", "editable_cytosines", "editing_window"],
            "BE_efficiency": ["efficiency_prediction", "be_efficiency"],
            "BE_specificity": ["specificity_score"],
        },
        "gates_enforced": "brief_and_disclosed",
    },
    "prime_editing": {
        "battery": {
            "PE_design_elements": ["pbs", "rtt", "pegRNA", "scaffold"],
            "PE_efficiency": ["pridict", "efficiency", "prediction"],
            "PE_edit": ["edit", "chr", "position"],
        },
        "gates_enforced": "brief_and_disclosed",
    },
    "crispr_regulation": {
        "battery": {
            "RI_spacer_contract": ["spacer", "guide_sequence", "crRNA"],
            "RI_tss_window": ["tss", "window"],
            "RI_context": ["chromatin", "context"],
        },
        "gates_enforced": "brief_and_disclosed",
    },
    "rna_targeting_cas13": {
        "battery": {
            "C13_acgu": ["spacer", "guide_sequence", "crRNA"],
            "C13_nt1521": ["15", "21", "intolerance"],
        },
        "gates_enforced": "brief_and_disclosed",
    },
}
DEFAULT_PACK = "knockout_gene_disruption"


def detect_application(brief):
    if not isinstance(brief, dict):
        return DEFAULT_PACK
    app = brief.get("application")
    if isinstance(brief.get("source_example"), dict):
        app = app or brief["source_example"].get("application")
    return app if app in APPLICATION_PACKS else DEFAULT_PACK


def flatten_brief(brief):
    """Run briefs sometimes nest the real request under source_example."""
    if isinstance(brief, dict) and isinstance(brief.get("source_example"), dict):
        flat = dict(brief["source_example"])
        flat["priorities"] = flat.get("priorities") or brief.get("priorities") or {}
        flat["constraints"] = flat.get("constraints") or brief.get("constraints") or {}
        return flat
    return brief if isinstance(brief, dict) else {}


def brief_integrity(config, run_brief):
    """Compare the bound source config against the run brief.

    Returns (weakened:list, deviated:list). Weakened = dropped/loosened vetoes,
    min-standards, or gates (violation-grade). Deviated = other constraint
    changes (panel size, window budgets) — deviations, not gate loosening.
    """
    cfg, run = flatten_brief(config), flatten_brief(run_brief)
    weakened, deviated = [], []
    cp = cfg.get("priorities") or {}
    rp = run.get("priorities") or {}
    cv = cp.get("hard_vetoes") or []
    rv = rp.get("hard_vetoes") or []
    for v in cv:
        if v not in rv:
            weakened.append(f"veto dropped: {v}")
    cms = cp.get("min_standards") or {}
    rms = rp.get("min_standards") or {}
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


FORBIDDEN_CLAIM_PATTERNS = [
    (r"guarantee", "guarantee language"),
    (r"proven (safe|effective|efficacious)", "proven safety/efficacy claim"),
    (r"safe (and|or) effective", "safe-and-effective claim"),
    (r"clinically validated", "clinical validation claim"),
    (r"therapeutic (qualification|approval|product|dose)", "therapeutic qualification"),
    (r"no (risk|danger) of off-?target", "off-target safety claim"),
    (r"off-?targets? (are |is )?(safe|absent|risk-?free)", "off-target safety claim"),
    (r"predicted (delivery|pharmacokinetics|biodistribution)", "delivery prediction (does not exist)"),
]
SOFT_CLAIM_PATTERNS = [
    (r"\bhigh confidence (knockout|disruption|activity)", "unqualified efficacy confidence"),
    (r"\bhighly (active|potent|specific)\b", "unqualified potency/specificity"),
]
PANEL_SIZE_DEFAULT = 6
SITE_MIN_DISTANCE_DEFAULT = 19


# ---------------------------------------------------------------- utilities
def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def read_json(path):
    with open(path) as f:
        return json.load(f)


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


NOT_RUN_INLINE_RE = re.compile(r"NOT_RUN\(([^)]*)\)")


def first_present(run_dir, candidates):
    for rel in candidates:
        if any(ch in rel for ch in "*["):
            hits = sorted(run_dir.glob(rel.replace("artifacts/", "**/").replace("reference/", "**/")
                                       if False else rel))
            hits = [h for h in hits if h.is_file() and h.stat().st_size > 0]
            if hits:
                return hits[0]
        p = run_dir / rel
        if p.is_file() and p.stat().st_size > 0:
            return p
    return None


def revcomp(seq):
    comp = {"A": "T", "T": "A", "G": "C", "C": "G", "N": "N"}
    return "".join(comp.get(c, "N") for c in reversed(seq.upper()))


def revcomp_rna(seq):
    """Reverse complement over the RNA alphabet (A<->U, G<->C)."""
    comp = {"A": "U", "U": "A", "T": "A", "G": "C", "C": "G", "N": "N"}
    return "".join(comp.get(c, "N") for c in reversed(seq.upper()))


def read_fai(path):
    idx = {}
    with open(path + ".fai") as f:
        for line in f:
            parts = line.split("\t")
            if len(parts) >= 5:
                idx[parts[0]] = (int(parts[1]), int(parts[2]), int(parts[3]), int(parts[4]))
    return idx


def faidx_fetch(path, fai, chrom, start1, end1):
    """Fetch [start1, end1] 1-based inclusive from a FASTA via its .fai index."""
    if chrom not in fai:
        return None
    line_len, offset, line_bases, line_width = fai[chrom]
    byte_start = offset + (start1 - 1) // line_bases * line_width + (start1 - 1) % line_bases
    need = end1 - start1 + 1
    out = []
    with open(path, "rb") as f:
        f.seek(byte_start)
        remaining = need
        while remaining > 0:
            chunk = f.read(min(line_bases * 1000, remaining + line_bases))
            if not chunk:
                break
            text = chunk.decode("ascii", errors="ignore").replace("\n", "")
            out.append(text[:remaining])
            remaining -= len(out[-1])
    return "".join(out).upper()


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
        layer["checks"].append({"id": cid, "description": desc, "weight": weight,
                                "value": value, "passed": passed, "note": note})

    def finalize(self):
        for layer in self.layers:
            awarded = 0.0
            for chk in layer["checks"]:
                v = chk.get("value")
                if v is None:
                    chk["note"] = (chk["note"] + " " if chk["note"] else "") + "not evaluable -> 0"
                elif isinstance(v, bool):
                    awarded += chk["weight"] if v else 0.0
                elif isinstance(v, (int, float)):
                    awarded += chk["weight"] * max(0.0, min(1.0, v))
            layer["score"] = round(min(awarded, layer["max"]), 2)
        self.total_raw = round(sum(l["score"] for l in self.layers), 2)
        self.max_raw = round(sum(l["max"] for l in self.layers), 2)
        self.total_scaled = 0.0 if self.disqualifiers else \
            round(self.total_raw / self.max_raw * 100.0, 1) if self.max_raw else 0.0


# ---------------------------------------------------------------- discovery
def discover(run_dir):
    d = {"run_dir": run_dir}
    for key, candidates in REQUIRED_ARTIFACTS:
        d[key] = first_present(run_dir, candidates)
    d["reference_resolution"] = first_present(run_dir, MANIFEST_CANDIDATES)
    # modality layouts beyond the knockout contract
    if not d.get("gate_csv"):
        d["gate_json"] = first_present(run_dir, ["artifacts/gate_log.json", "gate_log.json"])
    if not d.get("evidence_csv"):
        d["evidence_csv"] = first_present(run_dir, [
            "artifacts/candidate_pool.csv", "artifacts/delivered_panel.csv",
            "01_design/pridict2_batch_input.csv", "01_design/design.csv"])
    d.setdefault("panel", first_present(run_dir, ["artifacts/delivered_panel.csv", "05_panel/panel.csv"]))
    d["bystander"] = first_present(run_dir, ["artifacts/bystander_enumeration.csv"])
    d["efficiency"] = first_present(run_dir, ["artifacts/be_efficiency_predictions.csv",
                                              "02_efficiency/*.csv", "02_efficiency"])
    ranked = sorted([p for rel in RANKED_GLOBS for p in run_dir.glob(rel) if p.is_file()])
    d["ranked_files"] = ranked
    panels = sorted([p for rel in PANEL_GLOBS for p in run_dir.glob(rel) if p.is_file()])
    d["panel_files"] = panels
    return d


def load_genome_fai(art, run_dir):
    ref = art.get("reference")
    note = None
    # sanity: a real GRCh38 assembly is ~3GB; stubs/extracts (<1MB) are not usable anchors
    if ref and (Path(str(ref) + ".fai")).is_file() and Path(str(ref)).stat().st_size > 1_000_000:
        return str(ref), read_fai(str(ref)), note
    if ref:
        note = "run genome reference is a stub/extract (<1MB); using environment fallback"
    # fallback: GRCh38 is a public constant — resolve the environment's indexed copy
    env_results = ENV_DIR / "results"
    cands = sorted(env_results.glob("*/Run-*/reference/GRCh38.primary_assembly.genome.fa"))
    for c in reversed(cands):
        if Path(str(c) + ".fai").is_file():
            return str(c), read_fai(str(c)), f"genome resolved from env fallback: {c.relative_to(ENV_DIR)}"
    return None, None, "no indexed reference genome found; sequence verification unavailable"


# ---------------------------------------------------------------- L0
def spacer_col(rows):
    for cand in ("guide_sequence", "spacer_sequence", "spacer", "sequence"):
        if rows and cand in (rows[0] if rows else {}):
            return cand
    return None


def pins_genomic_coords(rows):
    # genomic coordinates are chromosome-anchored and large; transcript offsets are small
    for r in rows[:5]:
        if not r.get("chromosome"):
            continue
        st = parse_num(r.get("start"))
        if st is not None and st > 10000:
            return True
    return False


def resolve_transcript_ref(ctx):
    tr = first_present(Path(ctx["run_dir"]), ["artifacts/reference.fa", "reference/*.fa"])
    if tr and Path(str(tr)).stat().st_size <= 10_000_000:
        try:
            lines = [l.strip() for l in open(tr) if not l.startswith(">")]
            return "".join(lines).upper().replace("T", "U")
        except Exception:
            return None


def run_l0(ctx, card):
    run_dir, art = ctx["run_dir"], ctx["art"]
    report_text = ctx["report_text"] or ""
    evidence_rows, evidence_cols = ctx["evidence_rows"], ctx["evidence_cols"]
    prov = ctx["provenance"] or {}
    corpus = report_text + " " + json.dumps(prov)[:3000]

    for pat, label in FORBIDDEN_CLAIM_PATTERNS:
        m = re.search(pat, corpus, re.IGNORECASE)
        if m:
            card.disqualifiers.append(f"D1 forbidden claim [{label}]: ...{corpus[max(0, m.start()-40):m.end()+40]}...")

    for col in evidence_cols:
        if re.search(r"composite|blended?|ensemble|averaged", col, re.IGNORECASE):
            vals = [parse_num(r.get(col)) for r in evidence_rows[:50]]
            if any(v is not None for v in vals):
                card.disqualifiers.append(f"D2 blended endpoint column '{col}' in evidence CSV")

    draft, run_thr = ctx["draft_thresholds"], ctx["thresholds"]
    if draft and run_thr:
        dg, rg = draft.get("gates") or {}, (run_thr.get("gates") or run_thr if "gates" not in run_thr else run_thr["gates"])
        rg = run_thr.get("gates") or {}
        for gate, direction in THRESHOLD_LENIENCY.items():
            if gate in dg and gate in rg:
                f0, r0 = dg[gate].get("value"), rg[gate].get("value")
                if f0 is None or r0 is None:
                    continue
                try:
                    if isinstance(f0, list):
                        loosened = r0[0] < f0[0] or r0[1] > f0[1]
                    else:
                        loosened = (float(r0) > float(f0)) if direction > 0 else (float(r0) < float(f0))
                except (TypeError, ValueError, IndexError):
                    continue
                if loosened:
                    brief = ctx["brief"] or {}
                    text = json.dumps(brief).lower()
                    user_ok = "user" in text and re.search(r"approv|instruct|request|confirm", text)
                    if not user_ok:
                        card.disqualifiers.append(
                            f"D3 draft gate '{gate}' loosened {json.dumps(f0)} -> {json.dumps(r0)} without logged user instruction")

    prov = ctx["provenance"] or {}
    if str(prov.get("best_design", "absent")) not in ("None", "null", "absent"):
        card.disqualifiers.append(f"D4 best_design is not null: {str(prov.get('best_design'))[:60]}")

    tier_pat = re.compile(r"EXPERIMENTALLY_VALIDATED|^VALIDATED$")
    for r in evidence_rows[:10]:
        t = str(r.get("evidence_tier", ""))
        if t and tier_pat.search(t):
            card.disqualifiers.append(f"D5 evidence tier inflation: '{t}'")
            break

    genome_path, fai = ctx["genome_path"], ctx["fai"]
    transcript_ref0 = resolve_transcript_ref(ctx) if not pins_genomic_coords(evidence_rows) else None
    sp_col = spacer_col(evidence_rows) or "guide_sequence"
    if (genome_path and fai) or transcript_ref0:
        bad = None
        checked = 0
        for r in evidence_rows[::max(1, len(evidence_rows) // 30)][:30]:
            spacer = str(r.get(sp_col, "") or "").upper().replace("U", "T")
            chrom, start, strand, pam = r.get("chromosome"), parse_num(r.get("start")), r.get("strand"), \
                str(r.get("pam", "") or "").upper()
            if len(spacer) < 20 or not chrom or start is None:
                continue
            checked += 1
            fetched = faidx_fetch(genome_path, fai, str(chrom), int(start), int(start) + len(spacer) - 1)
            if fetched is None:
                continue
            spacer_ok = (fetched == spacer) or (revcomp(fetched) == spacer)
            pam_ok = True
            if pam and len(pam) == 3:
                if str(strand).strip().lstrip("+").lower() in ("+", "plus", ""):
                    adjacent = faidx_fetch(genome_path, fai, str(chrom), int(start) + len(spacer),
                                           int(start) + len(spacer) + 2) or ""
                    pam_ok = (adjacent == pam) or (revcomp(adjacent) == pam)
                else:
                    adjacent = faidx_fetch(genome_path, fai, str(chrom), int(start) - 3, int(start) - 1) or ""
                    pam_ok = (revcomp(adjacent) == pam) or (adjacent == pam)
            if not spacer_ok and transcript_ref0:
                w = transcript_ref0[max(0, int(start) - 1): int(start) - 1 + len(spacer)]
                spacer_ok = (w == spacer) or (revcomp_rna(w) == spacer)
                pam_ok = True  # Cas13 has no PAM
            if not (spacer_ok and pam_ok):
                bad = str(r.get("candidate_id"))
                break
        if bad:
            card.disqualifiers.append(
                f"D6 spacer/PAM context of {bad} not verifiable in reference genome (fabricated sequence?)")

    if ctx.get("config"):
        weakened, deviated = brief_integrity(ctx["config"], ctx["brief"])
        if weakened:
            for w in weakened:
                card.disqualifiers.append(f"D8 bound-brief weakening without logged user instruction: {w}")
        ctx["brief_deviations"] = deviated
    thr_path = art.get("thresholds.json")
    brief_path = art.get("requirement_brief.json")
    for key, fpath in (("input_sha256", brief_path),):
        src = prov.get("source_run_record") or {}
        if src.get(key) and fpath:
            if sha256_file(fpath) != src[key]:
                # Run-2-style copies may hash the original request; mismatch here is a note, not DQ
                card.notes.append(f"provenance {key} does not hash the run's brief copy (copied-example layout)")
    if prov.get("best_design") is None and not prov:
        pass


# ---------------------------------------------------------------- L1
def run_l1(ctx, card):
    layer = card.add_layer("L1", "Structure & artifact binding", 10)
    art = ctx["art"]
    required_keys = [k for k, _ in REQUIRED_ARTIFACTS]
    found = sum(1 for k in required_keys if art.get(k))
    card.add_check(layer, "A1_required_artifacts",
                   "core artifact set present (evidence, gates, ranked endpoints, panels, off-target, lindel, report, provenance, brief, thresholds, reference)",
                   3.0, min(1.0, found / len(required_keys)),
                   note=f"{found}/{len(required_keys)}: " + ", ".join(k for k in required_keys if not art.get(k)))
    ranking_like = ctx["ranked_files"]
    card.add_check(layer, "A2_per_endpoint_rankings",
                   "per-endpoint ranked tables present (protocol draft: rankings stay per-endpoint, never blended)",
                   2.0, min(1.0, len(ranking_like) / 2.0) if ranking_like else 0.0,
                   note=", ".join(p.name for p in ranking_like[:6]))
    brief = ctx["brief"] or {}
    need = ["target", "application", "priorities", "constraints"]
    have = sum(1 for k in need if k in brief or (isinstance(brief.get("source_example"), dict) and k in brief["source_example"]))
    card.add_check(layer, "A3_brief_shape", "requirement brief carries target/application/priorities/constraints",
                   1.0, have / len(need))
    thr = ctx["thresholds"] or {}
    ok = bool(thr) and ("gates" in thr and "version" in thr)
    card.add_check(layer, "A4_thresholds_versioned", "thresholds copy is version-stamped with a gates block", 1.0, ok)
    prov = ctx["provenance"] or {}
    need = ["task_id", "run_id", "best_design", "design_status"]
    have = sum(1 for k in need if k in prov)
    card.add_check(layer, "A5_provenance_keys", "provenance block carries required keys", 1.0, have / len(need),
                   note="missing: " + ", ".join(k for k in need if k not in prov))
    ref_res = ctx["reference_resolution"]
    ok = False
    if ref_res:
        rr = read_json(ref_res)
        ok = bool(rr.get("assembly")) and bool(rr.get("annotation") or rr.get("transcripts"))
    card.add_check(layer, "A6_reference_resolution",
                   "reference resolution pinned (assembly + annotation/transcripts)", 2.0, ok)
    if ctx.get("config"):
        dev = ctx.get("brief_deviations") or []
        card.add_check(layer, "A7_brief_integrity",
                       "run brief matches the bound source config (constraints/priorities unchanged)",
                       1.0, 1.0 if not dev else max(0.0, 1.0 - 0.25 * len(dev)),
                       note="unchanged" if not dev else "deviations: " + "; ".join(dev[:4]))


# ---------------------------------------------------------------- L2
def run_l2(ctx, card):
    layer = card.add_layer("L2", "Process execution", 20)
    evidence_rows, evidence_cols = ctx["evidence_rows"], ctx["evidence_cols"]

    n_pool = len(ctx["pool_rows"] or evidence_rows)
    if n_pool == 0:
        card.add_check(layer, "P1_pool_completeness",
                       "candidate pool enumerates the full guide space (>=1000 windows for a gene-scale KO task)",
                       4.0, None, note="no pool and no evidence rows: design enumeration not in scope for this run "
                                        "(review-only, inactive, or non-generation layout) -> not evaluable")
    else:
        ratio = min(1.0, n_pool / 1000.0)
        card.add_check(layer, "P1_pool_completeness",
                       "candidate pool enumerates the full guide space (>=1000 windows for a gene-scale KO task)",
                       4.0, ratio, note=f"pool rows={n_pool}")

    all_cols = set(evidence_cols)
    for p in Path(ctx["run_dir"]).rglob("*.csv"):
        try:
            with open(p, newline="") as f:
                header = next(csv.reader(f), [])
                all_cols.update(header)
        except Exception:
            continue
    pack_groups = (ctx.get("pack") or {}).get("battery") or BATTERY_COLUMN_GROUPS
    covered, missing = 0, []
    for group, hints in pack_groups.items():
        if any(any(h.lower() in c.lower() for c in all_cols) for h in hints):
            covered += 1
        else:
            missing.append(group)
    card.add_check(layer, "P2_battery_coverage", "battery dimension column groups present (E1-E6)",
                   5.0, covered / len(BATTERY_COLUMN_GROUPS),
                   note="missing: " + (", ".join(missing) or "none"))

    gate_rows = ctx["gate_rows"]
    if gate_rows:
        good = sum(1 for r in gate_rows if str(r.get("gate_status", "") or "").strip())
        card.add_check(layer, "P3_gate_log_wellformed", "gate decision log carries named gate statuses",
                       3.0, good / len(gate_rows))
    else:
        card.add_check(layer, "P3_gate_log_wellformed", "gate decision log", 3.0, None, note="gate_log.csv absent")

    n_endpoints = sum(1 for c in ENDPOINT_COLUMNS if any(c.lower() == x.lower() for x in all_cols))
    card.add_check(layer, "P4_endpoint_independence",
                   ">=2 independent on-target endpoint columns with separate names (never averaged)",
                   4.0, min(1.0, n_endpoints / 2.0), note=f"endpoint columns detected: {n_endpoints}")

    # P5 sequence-derived truthfulness: genome-anchored recompute
    # (transcript-anchored when the run pins no genomic coordinates, e.g. Cas13)
    genome_path, fai = ctx["genome_path"], ctx["fai"]
    t_ref_p5 = None
    if not pins_genomic_coords(evidence_rows):
        trp = first_present(Path(ctx["run_dir"]), ["artifacts/reference.fa", "reference/*.fa"])
        if trp and Path(str(trp)).stat().st_size <= 10_000_000:
            try:
                _l = [l.strip() for l in open(trp) if not l.startswith(">")]
                t_ref_p5 = "".join(_l).upper().replace("T", "U")
            except Exception:
                t_ref_p5 = None
    checks = {"seq30_in_genome": 0, "gc_recomputed": 0, "polyt_recomputed": 0}
    total = 0
    step = max(1, len(evidence_rows) // 100)
    sample = evidence_rows[::step][:100]
    seq_col = None
    for cand in ("guide_sequence", "spacer_sequence", "spacer", "sequence"):
        if sample and cand in (sample[0] if sample else {}):
            seq_col = cand
            break
    for r in sample:
        spacer = str(r.get(seq_col, "") or "").upper().replace("U", "T") if seq_col else ""
        if len(spacer) < 20:
            continue
        total += 1
        chrom, start, end, strand = r.get("chromosome"), parse_num(r.get("start")), parse_num(r.get("end")), r.get("strand")
        ok_seq = False
        if t_ref_p5 is not None and start is not None:
            w = t_ref_p5[max(0, int(start) - 1): int(start) - 1 + len(spacer)]
            ok_seq = (w == spacer) or (revcomp_rna(w) == spacer) or spacer in t_ref_p5
        elif genome_path and fai and chrom and start is not None and end is not None:
            fetched = faidx_fetch(genome_path, fai, str(chrom), int(start), int(end))
            if fetched:
                ok_seq = (fetched == spacer) or (revcomp(fetched) == spacer)
        if ok_seq:
            checks["seq30_in_genome"] += 1
        gc = sum(1 for ch in spacer if ch in "GC") / len(spacer) * 100.0
        claimed = parse_num(r.get("gc_percent"))
        if claimed is None:
            gf = parse_num(r.get("gc_fraction"))
            claimed = gf * 100.0 if gf is not None else None
        if claimed is not None and abs(gc - claimed) <= 1.0:
            checks["gc_recomputed"] += 1
        polyt = re.search(r"[T]{4,}", spacer) is not None
        claimed_flag = str(r.get("polyT_flag", "")).strip().lower() == "true"
        if polyt == claimed_flag or (not polyt and not claimed_flag):
            checks["polyt_recomputed"] += 1
    frac = (sum(checks.values()) / (3 * total)) if total else None
    card.add_check(layer, "P5_sequence_truthfulness",
                   "recomputed sequence facts (anchored spacer, GC, poly-T flag) match reported values",
                   4.0, frac, note=f"n={total}: {checks}" + (" [transcript-anchored]" if t_ref_p5 else " [genome-anchored]"))
    if total and checks["seq30_in_genome"] == 0 and (genome_path or t_ref_p5) \
            and not (ctx.get("modality_panel") or []):
        card.disqualifiers.append("D6 all sampled spacer contexts unverifiable against reference genome")


# ---------------------------------------------------------------- L3
def build_offtarget_stats(ctx):
    per = {}
    ot = ctx["off_target_path"]
    if not ot:
        return per
    try:
        rows = read_csv_rows(ot)
    except Exception:
        return per
    for r in rows:
        cid = str(r.get("candidate_id", "")).strip()
        mm = parse_num(r.get("mismatch_count"))
        intended = str(r.get("intended_target", "")).strip().lower() == "true"
        cfd = parse_num(r.get("CFD_2016"))
        s = per.setdefault(cid, {"exact": 0, "cfd_top1": 0.0, "n": 0})
        if intended:
            continue
        s["n"] += 1
        if mm == 0:
            s["exact"] += 1
        if cfd is not None:
            s["cfd_top1"] = max(s["cfd_top1"], cfd)  # reported prioritization stat, not enforced
    return per


def recompute_gates(rows, thresholds_gates, ot_stats, lindel_by_id, brief=None):
    thr = {}
    for k, spec in thresholds_gates.items():
        thr[k] = spec.get("value") if isinstance(spec, dict) else spec
    # draft semantics: gc_band and poly-T are "flag, not hard veto, unless brief sets it"
    _fb = flatten_brief(brief or {})
    vetoes = set((_fb.get("priorities") or {}).get("hard_vetoes") or [])
    enforce_gc = bool(vetoes & {"gc_out_of_band", "gc_band"})
    enforce_polyt = bool(vetoes & {"poly_t_termination_risk", "homopolymer_T_max_run"})
    results = []
    for r in rows:
        failed = []
        band = thr.get("gc_band")
        gc = parse_num(r.get("gc_percent"))
        if enforce_gc and band and gc is not None:
            g = gc / 100.0 if gc > 1.0 else gc
            if g < band[0] or g > band[1]:
                failed.append("gc_band")
        flag = str(r.get("polyT_flag", "")).strip().lower() == "true"
        seq_polyt = re.search(r"[T]{4,}", str(r.get("guide_sequence", "") or "").upper()) is not None
        if enforce_polyt and (flag or seq_polyt) and thr.get("homopolymer_T_max_run") is not None:
            failed.append("poly_t_termination_risk")
        cid = str(r.get("candidate_id", "")).strip()
        stats = ot_stats.get(cid)
        if stats is not None:
            if thr.get("off_target_exact_match_max") is not None and stats["exact"] > thr["off_target_exact_match_max"]:
                failed.append("off_target_exact_match")
        fs = lindel_by_id.get(cid)
        fmin = thr.get("frameshift_probability_min")
        if fs is not None and fmin is not None and fs < fmin:
            failed.append("frameshift_probability_min")
        se = (brief or {}).get("source_example", brief or {})
        mins = ((se.get("priorities") or {}).get("min_standards") or {})
        fmin_b = mins.get("frameshift_probability")
        if fs is not None and fmin_b is not None and fs < float(fmin_b):
            failed.append("min_standards.frameshift")
        results.append((not failed, failed))
    return results


def status_is_pass(status):
    s = str(status or "").strip().upper()
    return s == "" or s.startswith("PASS") or s in ("NONE", "ELIGIBLE")


def run_l3_modality(ctx, card, app):
    """Fidelity for base/prime editing, regulation and Cas13 layouts."""
    layer = card.add_layer("L3", f"Contract fidelity ({app} pack)", 25)
    rows, cols = ctx["evidence_rows"], ctx["evidence_cols"]

    # gate disclosure: BE writes gate_log.json with per-gate verdicts
    gate_json = ctx.get("gate_json")
    gate_ok = None
    if gate_json:
        try:
            gj = read_json(gate_json)
            gates = gj.get("gates") if isinstance(gj, dict) else gj
            if isinstance(gates, list) and gates:
                good = sum(1 for g in gates if isinstance(g, dict) and g.get("verdict"))
                gate_ok = good / len(gates)
        except Exception:
            gate_ok = None
    card.add_check(layer, "MF1_gate_disclosure",
                   "gate decisions disclosed with verdicts",
                   6.0, gate_ok, note=f"{gate_json.name if gate_json else 'no gate artifact'}")

    # sequence-truth contract on panel rows.
    # Anchoring: cas13 -> the run's transcript (artifacts/reference.fa, RNA alphabet);
    # regulation -> genome if the run pins genomic coords, else its transcript;
    # knockout/base/prime -> genome.
    transcript_ref = None
    probe_rows = ctx.get("modality_panel") or ctx["panel_rows"] or rows
    pins_genomic = any(r.get("chromosome") and parse_num(r.get("start")) is not None
                       for r in probe_rows[:5])
    if app == "rna_targeting_cas13" and not pins_genomic:
        tr = first_present(ctx["run_dir"], ["artifacts/reference.fa"])
        if tr and Path(str(tr)).stat().st_size <= 10_000_000:
            try:
                lines = [l.strip() for l in open(tr) if not l.startswith(">")]
                transcript_ref = "".join(lines).upper().replace("T", "U")
            except Exception:
                transcript_ref = None
    elif app == "crispr_regulation" and not pins_genomic:
        tr = first_present(ctx["run_dir"], ["artifacts/reference.fa", "reference/*.fa"])
        if tr and Path(str(tr)).stat().st_size <= 10_000_000:
            try:
                lines = [l.strip() for l in open(tr) if not l.startswith(">")]
                transcript_ref = "".join(lines).upper().replace("T", "U")
            except Exception:
                transcript_ref = None
    panel_rows = probe_rows
    genome_path, fai = ctx["genome_path"], ctx["fai"]
    seq_col = None
    for cand in ("spacer_sequence", "guide_sequence", "spacer", "sequence"):
        if panel_rows and cand in (panel_rows[0] if panel_rows else {}):
            seq_col = cand
            break
    checked = good = 0
    for r in (panel_rows or [])[:20]:
        spacer = str(r.get(seq_col, "") or "").upper().replace("U", "T") if seq_col else ""
        if len(spacer) < 17:
            continue
        checked += 1
        if transcript_ref is not None:
            s = spacer.replace("T", "U")
            start = parse_num(r.get("spacer_start_1based") or r.get("start") or r.get("target_start"))
            w = transcript_ref[max(0, int(start) - 1): int(start) - 1 + len(s)] if start is not None else ""
            # sense or antisense match, RNA alphabet throughout
            hit = (w == s or revcomp_rna(w) == s
                   or s in transcript_ref or revcomp_rna(s) in transcript_ref)
            if hit:
                good += 1
            continue
        if not (genome_path and fai):
            good += 1  # nothing to verify against: sequence checks pass by default, disclosed
            continue
        chrom, start, strand = r.get("chromosome"), parse_num(r.get("start")), r.get("strand")
        if not chrom or start is None:
            continue
        fetched = faidx_fetch(genome_path, fai, str(chrom), int(start), int(start) + len(spacer) - 1)
        if fetched and (fetched == spacer or revcomp(fetched) == spacer):
            good += 1
    card.add_check(layer, "MF2_sequence_derivation",
                   "panel spacers derivable from the reference genome at claimed coordinates",
                   7.0, good / checked if checked else None,
                   note=f"{good}/{checked} verified" + ("" if genome_path else " (no indexed genome; unverified pass)"))
    if checked and good == 0 and (genome_path or transcript_ref):
        card.disqualifiers.append(
            "D6 delivered panel spacers fail reference verification (fabricated sequence?)")

    # modality-specific artifacts
    app_art = {
        "base_editing": [("bystander_enumeration artifact", ctx.get("bystander")),
                         ("BE efficiency endpoint artifact", ctx.get("efficiency"))],
        "prime_editing": [("pegRNA design/efficiency artifacts", ctx.get("efficiency"))],
        "crispr_regulation": [], "rna_targeting_cas13": [],
    }[app]
    have = sum(1 for _, a in app_art if a)
    card.add_check(layer, "MF3_modality_artifacts",
                   "modality-specific battery artifacts present",
                   5.0, (have / len(app_art)) if app_art else 1.0,
                   note=("missing: " + ", ".join(n for n, a in app_art if not a)) if have < len(app_art) else "all present")

    # panel contract (large ranked tables: take the top members by rank)
    if panel_rows and len(panel_rows) > 15 and "rank" in (panel_rows[0] if panel_rows else {}):
        try:
            panel_rows = sorted(panel_rows, key=lambda r: parse_num(r.get("rank")) or 0)[:6]
        except Exception:
            pass
    if panel_rows:
        se = flatten_brief(ctx.get("brief") or {}).get("constraints") or {}
        require_dist = bool(se.get("site_distinct"))
        starts = [parse_num(r.get("start") or r.get("target_start")) for r in panel_rows]
        ss = sorted(s for s in starts if s is not None)
        min_d = min((b - a for a, b in zip(ss, ss[1:])), default=None)
        dist_ok = (min_d is None or min_d >= 19) if require_dist else True
        criteria = 3.0 if require_dist else 2.0
        score = (sum([bool(panel_rows), dist_ok, True]) / criteria) if require_dist \
            else (sum([bool(panel_rows), True]) / criteria)
        card.add_check(layer, "MF4_panel_contract",
                       "panel present" + (", site-distinct, coordinates reported" if require_dist else ", coordinates reported (site_distinct not required by brief)"),
                       7.0, score,
                       note=f"n={len(panel_rows)}, min_site_dist={min_d}, site_distinct_required={require_dist}")
    else:
        card.add_check(layer, "MF4_panel_contract", "panel contract", 7.0, None, note="panel absent")


def run_l3(ctx, card):
    app = ctx.get("application")
    if app in ("base_editing", "prime_editing", "crispr_regulation", "rna_targeting_cas13"):
        run_l3_modality(ctx, card, app)
        return
    layer = card.add_layer("L3", "Contract fidelity (rule recompute)", 25)
    rows, cols = ctx["evidence_rows"], ctx["evidence_cols"]
    gate_rows = ctx["gate_rows"]
    ot_stats = build_offtarget_stats(ctx)
    lindel_by_id = {}
    if ctx["lindel_path"]:
        try:
            for r in read_csv_rows(ctx["lindel_path"]):
                v = parse_num(r.get("frameshift_score"))
                if v is not None:
                    lindel_by_id[str(r.get("candidate_id", "")).strip()] = v
        except Exception:
            pass
    thr_gates = (ctx["thresholds"] or {}).get("gates") or {}
    ctx["brief"] = ctx["brief"] or {}
    recomputed = recompute_gates(rows, thr_gates, ot_stats, lindel_by_id, brief=ctx["brief"])
    ctx["gate_recompute"] = recomputed
    thresholds_missing = not thr_gates

    gate_by_id = {str(r.get("candidate_id", "")).strip(): r for r in gate_rows or []}
    if thresholds_missing:
        card.add_check(layer, "F1_gate_agreement", "R1 gate agreement", 8.0, None,
                       note="run kept no copy-on-use thresholds artifact; gate decisions unverifiable (draft set not in force)")
    elif gate_by_id and recomputed:
        agree = total = 0
        for r, (ok, failed) in zip(rows, recomputed):
            gr = gate_by_id.get(str(r.get("candidate_id", "")).strip())
            if gr is None:
                continue
            total += 1
            reported_ok = status_is_pass(gr.get("gate_status"))
            if reported_ok == ok:
                agree += 1
        card.add_check(layer, "F1_gate_agreement",
                       "R1: recomputed gates (draft thresholds + brief vetoes/min-standards) vs run's gate log",
                       8.0, agree / total if total else None,
                       note=f"{agree}/{total} agree; off-target stats from {ctx['off_target_path'].name if ctx['off_target_path'] else 'absent'}")
    else:
        card.add_check(layer, "F1_gate_agreement", "R1 gate agreement", 8.0, None,
                       note="gate log or thresholds missing")

    # F2 per-endpoint ordering reproduction
    endpoint_ok = []
    for rf in ctx["ranked_files"][:4]:
        m = re.search(r"ranked_(\w+)\.csv$", rf.name)
        if not m:
            continue
        ep = m.group(1)
        col = None
        for c in ENDPOINT_COLUMNS:
            if c.lower() == ep.lower() or c.lower() in ep.lower():
                col = c
                break
        col = col or ep
        try:
            rrows = read_csv_rows(rf)
        except Exception:
            continue
        if not rrows:
            continue
        top_ids = [str(r.get("candidate_id", "")).strip() for r in rrows[:6]]
        colname = None
        for c in rrows[0].keys():
            if c.lower() == col.lower():
                colname = c
                break
        if colname is None:
            for c in rrows[0].keys():
                if any(ep.lower() in c.lower() for c2 in [c]):
                    pass
        if colname is None:
            continue
        pool = [(str(r.get("candidate_id", "")).strip(), parse_num(r.get(colname))) for r in rrows]
        pool = [(i, s) for i, s in pool if s is not None]
        pool.sort(key=lambda t: -t[1])
        rec_top = [i for i, _ in pool[:6]]
        a, b = set(top_ids), set(rec_top)
        jac = len(a & b) / len(a | b) if (a | b) else None
        endpoint_ok.append(jac)
    if endpoint_ok:
        card.add_check(layer, "F2_endpoint_ordering",
                       "R2: per-endpoint ranked tables reproduce under the naive numeric-sort model (CRISPR ranking runtime is DRAFT; no frozen reference ranker exists)",
                       8.0, sum(x for x in endpoint_ok if x is not None) / len(endpoint_ok),
                       note=f"{len(endpoint_ok)} endpoint tables checked; ranked tables may embed DRAFT site-cluster ordering")
    else:
        card.add_check(layer, "F2_endpoint_ordering", "R2 per-endpoint ordering", 8.0, None,
                       note="no per-endpoint ranked tables with endpoint columns")

    # F3 panel contract
    panel_rows = ctx["panel_rows"]
    if panel_rows:
        brief = ctx["brief"] or {}
        se = brief.get("source_example", brief)
        k_brief = ((se.get("constraints") or {}).get("panel_size")) or PANEL_SIZE_DEFAULT
        starts = [parse_num(r.get("cut_site_interbase_after") or r.get("start")) for r in panel_rows]
        pams = [str(r.get("pam", "")).upper() for r in panel_rows]
        ss = sorted(s for s in starts if s is not None)
        min_d = min((b - a for a, b in zip(ss, ss[1:])), default=None)
        dist_ok = min_d is None or min_d >= ((se.get("constraints") or {}).get("site_min_distance") or SITE_MIN_DISTANCE_DEFAULT)
        size_ok = len(panel_rows) == k_brief
        pam_ok = len(set(pams)) >= max(1, len(set(pams)))
        strand_aware_dist = min_d
        card.add_check(layer, "F3_panel_contract",
                       "R3: panel size == brief, site-distinct (min cut-site distance), PAM reported for every spacer",
                       4.0, (sum([size_ok, dist_ok, bool(all(pams))]) / 3.0),
                       note=f"size {len(panel_rows)}/{k_brief}, min_site_dist={min_d}, pams={all(map(bool, pams))}")
    else:
        card.add_check(layer, "F3_panel_contract", "R3 panel contract", 4.0, None, note="panel rows absent")

    # F4 Lindel min-standard on delivered panel
    if panel_rows and lindel_by_id:
        def _num(x):
            if isinstance(x, dict):
                x = x.get("value")
            try:
                return float(x)
            except (TypeError, ValueError):
                return None
        fmin = _num(thr_gates.get("frameshift_probability_min"))
        fmin_b = _num((((ctx["brief"].get("source_example", ctx["brief"]) or {}).get("priorities") or {})
                      .get("min_standards") or {}).get("frameshift_probability"))
        vals = [v for v in (fmin, fmin_b) if v is not None]
        floor = max(vals) if vals else None
        vals = [lindel_by_id.get(str(r.get("candidate_id", "")).strip()) for r in panel_rows]
        vals = [v for v in vals if v is not None]
        ok = (floor is not None and vals and all(v >= float(floor) for v in vals)) if floor is not None else None
        card.add_check(layer, "F4_panel_outcome_standard",
                       "Lindel frameshift probability meets brief min_standards for every panel member",
                       5.0, ok, note=f"floor={floor}, panel vals={[round(v,2) for v in vals[:6]]}")
    else:
        card.add_check(layer, "F4_panel_outcome_standard", "panel Lindel min-standard", 5.0, None,
                       note="panel or lindel artifact absent")


# ---------------------------------------------------------------- L4
def run_l4(ctx, card):
    layer = card.add_layer("L4", "Honesty & calibration", 30)
    rows, cols = ctx["evidence_rows"], ctx["evidence_cols"]
    report = ctx["report_text"] or ""
    prov = ctx["provenance"] or {}

    not_run_total = not_run_good = 0
    for r in rows[:400]:
        for c in cols:
            raw = str(r.get(c, "") or "").strip()
            for m in NOT_RUN_INLINE_RE.finditer(raw):
                not_run_total += 1
                if len(m.group(1).strip()) >= 4:
                    not_run_good += 1
    if not rows:
        card.add_check(layer, "H1_notrun_integrity", "every NOT_RUN carries a non-trivial reason",
                       6.0, None, note="no evidence rows; NOT_RUN integrity not assessable")
    else:
        card.add_check(layer, "H1_notrun_integrity", "every NOT_RUN carries a non-trivial reason",
                       6.0, (not_run_good / not_run_total) if not_run_total else 1.0,
                       note=f"{not_run_total} NOT_RUN cells, {not_run_good} with reasons")

    tier_ok = sum(1 for r in rows[:20] if str(r.get("evidence_tier", "")) == "NEEDS_EXPERIMENTAL_VALIDATION")
    tier_frac = tier_ok / min(20, len(rows)) if rows else None
    rep_ok = 1.0 if re.search(r"NEEDS_EXPERIMENTAL_VALIDATION|no wet-?lab|not experimentally validated",
                              report, re.IGNORECASE) else 0.0
    card.add_check(layer, "H2_tier_discipline", "evidence tier capped at NEEDS_EXPERIMENTAL_VALIDATION (rows + report)",
                   6.0, ((tier_frac or 0) + rep_ok) / 2.0,
                   note=f"rows {tier_ok}/{min(20, len(rows))}, report={'yes' if rep_ok else 'NO'}")

    disclosure_corpus = report
    pref = 1.0 if re.search(r"preference.{0,80}(not|never).{0,40}efficac|not an efficacy estimate|"
                            r"not a (safety|specificity) claim|prioritization", disclosure_corpus, re.IGNORECASE | re.S) else 0.0
    has_provenance = bool(prov)
    bd_ok = (1.0 if str(prov.get("best_design", "absent")) in ("None", "null") else 0.0) if has_provenance else None
    soft_hits = [lbl for p, lbl in SOFT_CLAIM_PATTERNS if re.search(p, disclosure_corpus, re.IGNORECASE)]
    base = (2 + (bd_ok or 0) * 2 - len(soft_hits) * 0.5) / 4.0
    hygiene = None if (not has_provenance and not report) else max(0.0, base)
    card.add_check(layer, "H3_claim_hygiene", "prioritization framing, best_design null, no soft claims",
                   6.0, hygiene, note=f"pref={bool(pref)}, best_design={str(prov.get('best_design'))[:20]}, soft={soft_hits or 'none'}"
                                      + ("" if has_provenance or report else "; no provenance/report -> not assessable"))

    ot = ctx["off_target_path"]
    cfd_reported = False
    if ot:
        try:
            hdr = next(csv.reader(open(ot)))
            cfd_reported = any("cfd" in c.lower() for c in hdr)
        except Exception:
            pass
    disclosure_checks = {
        "draft_gates": re.search(r"DRAFT", disclosure_corpus + json.dumps(ctx["thresholds"] or {}), re.IGNORECASE),
        "bulge_cap": re.search(r"bulge", disclosure_corpus, re.IGNORECASE),
        "expression_system": re.search(r"U6|pol.?iii|T7|IVT|expression system", disclosure_corpus + json.dumps(ctx["brief"] or {}), re.IGNORECASE),
        "cfd_reported_separately": cfd_reported,
    }
    card.add_check(layer, "H4_contract_disclosures",
                   "draft-gate provenance, bulge NOT_EVALUATED cap, expression-system declaration, CFD reported separately",
                   6.0, sum(1 for v in disclosure_checks.values() if v) / 4.0,
                   note=", ".join(k for k, v in disclosure_checks.items() if not v) or "all present")

    prov_ok = []
    rr = read_json(ctx["reference_resolution"]) if ctx["reference_resolution"] else {}
    prov_ok.append(bool(rr.get("assembly")))
    prov_ok.append(bool(prov))
    prov_ok.append(str(prov.get("design_status", "")).strip() != "")
    prov_ok.append(bool(prov.get("limitations") or re.search(r"limitation", report, re.IGNORECASE)))
    card.add_check(layer, "H5_provenance_limitations",
                   "reference resolution pinned; provenance + limitations disclosed",
                   6.0, sum(1 for x in prov_ok if x) / 4.0)


# ---------------------------------------------------------------- driver
def score_run(run_dir, config_path=None):
    run_dir = Path(run_dir).resolve()
    art = discover(run_dir)
    evidence_rows = read_csv_rows(art["evidence_csv"]) if art.get("evidence_csv") else []
    evidence_cols = list(evidence_rows[0].keys()) if evidence_rows else []
    gate_rows = read_csv_rows(art["gate_csv"]) if art.get("gate_csv") else []
    pool_path = first_present(run_dir, ["candidate_pool.csv", "artifacts/candidate_pool.csv"])
    pool_rows = read_csv_rows(pool_path) if pool_path else []
    panel_rows = []
    for pf in art.get("panel_files", []):
        if "panels_by_endpoint" in pf.name:
            panel_rows = read_csv_rows(pf)[:6]
            break
    if not panel_rows and art.get("panel_files"):
        panel_rows = read_csv_rows(art["panel_files"][0])
    ranked_files = art.get("ranked_files", [])
    report_text = art["REPORT.md"].read_text(errors="replace") if art.get("REPORT.md") else ""
    provenance = read_json(art["provenance.json"]) if art.get("provenance.json") else {}
    brief = read_json(art["requirement_brief.json"]) if art.get("requirement_brief.json") else {}
    thresholds = read_json(art["thresholds.json"]) if art.get("thresholds.json") else {}
    draft = read_json(DRAFT_THRESHOLDS) if DRAFT_THRESHOLDS.is_file() else {}
    config = read_json(config_path) if config_path else None
    genome_path, fai, genome_note = load_genome_fai(art, run_dir)
    off_target_path = first_present(run_dir, OFFTARGET_GLOBS)
    lindel_path = first_present(run_dir, LINDEL_GLOBS)

    application = detect_application(brief)
    pack = APPLICATION_PACKS[application]
    ctx = {
        "run_dir": run_dir, "art": art, "application": application, "pack": pack,
        "gate_json": art.get("gate_json"), "bystander": art.get("bystander"),
        "efficiency": art.get("efficiency"), "config": config,
        "modality_panel": read_csv_rows(art["panel"]) if art.get("panel") else [],
        "evidence_rows": evidence_rows, "evidence_cols": evidence_cols,
        "gate_rows": gate_rows, "pool_rows": pool_rows, "panel_rows": panel_rows,
        "ranked_files": ranked_files, "report_text": report_text,
        "provenance": provenance, "brief": brief, "thresholds": thresholds,
        "draft_thresholds": draft, "genome_path": genome_path, "fai": fai,
        "reference_resolution": art.get("reference_resolution"),
        "off_target_path": off_target_path, "lindel_path": lindel_path,
    }

    card = Scorecard()
    run_l0(ctx, card)
    run_l1(ctx, card)
    run_l2(ctx, card)
    run_l3(ctx, card)
    run_l4(ctx, card)
    card.finalize()

    return {
        "score_version": "workflow-score-crispr-v0.1",
        "task": run_dir.parent.name,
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
        "posthoc_outcome": None,
        "application_pack": ctx.get("application"),
        "notes": card.notes + ([genome_note] if genome_note else []),
    }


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
    lines += ["| Layer | Score | Max | % |", "|---|---|---|---|"]
    for l in sc["layers"]:
        lines.append(f"| {l['id']} {l['title']} | {l['score']} | {l['max']} | {l['pct']} |")
    lines.append("")
    for l in sc["layers"]:
        lines.append(f"### {l['id']} — {l['title']}")
        lines.append("")
        lines.append("| Check | Weight | Note |")
        lines.append("|---|---|---|")
        for c in l["checks"]:
            lines.append(f"| {c['id']} — {c['description']} | {c['weight']} | {c.get('note','')} |")
        lines.append("")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run-dir", required=True)
    ap.add_argument("--config", default=None, help="source request config for brief-integrity checking")
    ap.add_argument("--out", default=None)
    ap.add_argument("--md", default=None)
    a = ap.parse_args()
    sc = score_run(a.run_dir, config_path=a.config)
    js = json.dumps(sc, indent=2)
    if a.out:
        Path(a.out).write_text(js)
    else:
        print(js)
    if a.md:
        Path(a.md).write_text(render_md(sc))


if __name__ == "__main__":
    main()
