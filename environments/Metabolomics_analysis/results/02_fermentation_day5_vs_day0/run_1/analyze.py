"""Reproduce metab_02 from the supplied local ISA sample/assay sheets and MAFs.
Run from any directory: python /path/to/results/analyze.py
Does not modify input files or consult external resources.
"""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import ttest_ind

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "input"
OUT = ROOT / "results"
FIELDS = ["metabolite", "database_identifier", "formula", "mz", "log2_fold_change", "p_value", "fdr", "vip", "direction"]

samples = pd.read_csv(DATA / "s_MTBLS15855.txt", sep="\t", dtype=str, keep_default_na=False)
assert samples["Sample Name"].is_unique
assert set(samples["Factor Value[Fermentation time]"]) == {"0", "5", "20"}
assert (samples["Unit"] == "day").all()
sample_index = samples.set_index("Sample Name")

rows = []
mapping = []
raw_counts = {}
excluded = {}
for polarity in ("negative", "positive"):
    maf = next(DATA.glob(f"m_*_{polarity}_reverse-phase_v2_maf.tsv"))
    assay = pd.read_csv(next(DATA.glob(f"a_*_{polarity}_reverse-phase.txt")), sep="\t", dtype=str, keep_default_na=False)
    assert assay["Sample Name"].is_unique
    assert set(assay["Sample Name"]) == set(sample_index.index)
    assert set(assay["Metabolite Assignment File"]) == {maf.name}
    assert (assay["Parameter Value[Scan polarity]"] == polarity).all()
    assert (assay["Sample Name"] == assay["MS Assay Name"]).all()
    assert (assay["Derived Spectral Data File"] == "").all()
    df = pd.read_csv(maf, sep="\t", dtype=str, keep_default_na=False)
    cols = [c for c in df.columns if c in set(assay["MS Assay Name"])]
    assert len(cols) == len(assay) == 9 and set(cols) == set(assay["MS Assay Name"])
    assert df.columns.is_unique
    for col in cols:
        a = assay.loc[assay["MS Assay Name"] == col].iloc[0]
        sample = a["Sample Name"]
        s = sample_index.loc[sample]
        # Explicitly guard against non-biological samples even if added to input.
        context = " ".join([sample, s["Source Name"], s["Characteristics[Sample type]"]]).lower()
        excluded_kind = any(token in context for token in ("qc", "blank", "pool", "quality control"))
        day = s["Factor Value[Fermentation time]"]
        mapping.append((polarity, col, sample, day, "excluded: QC/blank/pooled" if excluded_kind else ("included" if day in ("0", "5") else "excluded: day 20")))
    day0 = [col for col in cols if next(x for x in mapping if x[:2] == (polarity, col))[4] == "included" and sample_index.loc[assay.loc[assay["MS Assay Name"] == col, "Sample Name"].iloc[0], "Factor Value[Fermentation time]"] == "0"]
    day5 = [col for col in cols if next(x for x in mapping if x[:2] == (polarity, col))[4] == "included" and sample_index.loc[assay.loc[assay["MS Assay Name"] == col, "Sample Name"].iloc[0], "Factor Value[Fermentation time]"] == "5"]
    assert len(day0) == len(day5) == 3
    raw_counts[polarity] = len(df)
    named = df["metabolite_identification"].str.strip().ne("") & df["metabolite_identification"].str.strip().str.lower().ne("unidentified")
    excluded[polarity] = int((~named).sum())
    df = df.loc[named].copy()
    z = df[day0 + day5].apply(pd.to_numeric, errors="raise").to_numpy(dtype=float)
    assert np.isfinite(z).all() and (z > 0).all()
    d0, d5 = z[:, :3], z[:, 3:]
    p = ttest_ind(np.log2(d5), np.log2(d0), axis=1, equal_var=False, alternative="two-sided").pvalue
    fold = np.log2(d5.mean(axis=1) / d0.mean(axis=1))
    for index, (_, rec) in enumerate(df.iterrows()):
        rows.append(dict(metabolite=rec["metabolite_identification"], database_identifier=rec["database_identifier"], formula=rec["chemical_formula"], mz=rec["mass_to_charge"], log2_fold_change=fold[index], p_value=p[index], fdr=np.nan, vip="", direction="up" if fold[index] > 0 else "down"))

all_df = pd.DataFrame(rows, columns=FIELDS)
valid = all_df["p_value"].notna() & np.isfinite(all_df["p_value"])
n = int(valid.sum())
if n:
    ordered = all_df.loc[valid, "p_value"].sort_values(kind="stable")
    ranks = np.arange(1, n + 1)
    adjusted = np.minimum.accumulate((ordered.to_numpy() * n / ranks)[::-1])[::-1].clip(0, 1)
    all_df.loc[ordered.index, "fdr"] = adjusted
sig = all_df.loc[valid & all_df["log2_fold_change"].abs().ge(0.263) & all_df["p_value"].lt(0.05)].copy()
all_df.to_csv(OUT / "all_metabolites.csv", index=False)
sig.to_csv(OUT / "differential_metabolites.csv", index=False)

report = ["# Fermentation day 5 versus day 0 — MTBLS15855", "", "## Source and sample mapping", "", "Only the supplied local `input/` snapshot was used (the prompt's `data/` directory was not present). The `s_` sample sheet supplies fermentation time in days; each `a_` assay maps its sample to the corresponding MAF abundance column using `MS Assay Name` (equal to `Sample Name`; `Derived Spectral Data File` is empty here). Mapping was verified for every abundance column in both MAFs:", "", "| Ion mode | MAF abundance column | Sample | Day | Use |", "|---|---|---|---:|---|"]
report += [f"| {mode} | {col} | {sample} | {day} | {use} |" for mode, col, sample, day, use in mapping]
report += ["", "Day 0: YD0_1, YD0_2, YD0_3 (n = 3). Day 5: YD1_1, YD1_2, YD1_3 (n = 3). Day 20: YD2_1, YD2_2, YD2_3 (excluded). These same biological samples were measured in two ion modes, not six independent replicates per group. No QC, blank, or pooled entries appear in the supplied sample/assay sheets; none were used.", "", "## Methods and assumptions", "", f"- Both MAFs contain {sum(raw_counts.values()):,} feature rows ({raw_counts['negative']:,} negative; {raw_counts['positive']:,} positive). Excluded {sum(excluded.values()):,} rows labeled `unidentified` ({excluded['negative']:,} negative; {excluded['positive']:,} positive), since they are not named metabolites. Retained separate named MAF rows as separate mode-specific measurements; no cross-mode matching or collapsing by name. Distinct features can share a metabolite identity; consequently output rows are measurements rather than unique chemical identities.", "- Assumed MAF values are comparable relative abundances within each mode and that the biological tank replicates are independent. The supplied investigation metadata describe prior processing (PQN, QC-based correction and QC CV filtering); raw and QC measurements were not supplied, so these steps were not rerun or independently verified. No extra normalization, imputation, or sample filtering was applied. All target-sample abundances were positive, finite, and nonmissing.", "- Per named feature, used an independent, two-sided Welch two-sample t-test on log2(abundance) for day 5 versus day 0. Log transformation addresses right-skew/heteroscedasticity in positive LC-MS intensities; Welch does not assume equal group variances. This is an unpaired analysis (the metadata state independent tanks at each time point).", "- Fold change is **log2(mean of original day-5 abundances / mean of original day-0 abundances)**, not the difference of mean log intensities. A positive value means up at day 5. Called differentially abundant only if |log2 fold change| ≥ 0.263 and **raw** two-sided p < 0.05; thresholds are inclusive for fold change and strict for p. FDR is Benjamini–Hochberg adjustment across all finite p-values from both modes and is supplied as a sensitivity measure, not used for calls. No multivariate model was run; VIP is blank. Blank formula/identifier fields reproduce missing MAF values.", "- Columns do not include ion mode or a unique feature ID because the required CSV schema does not contain them; row order follows negative-mode MAF then positive-mode MAF. Repeated names/masses across modes are not independent chemical discoveries. All named features, including those lacking database IDs, were retained as putative identifications.", "", "## Findings", "", f"- Named features tested: {n:,} ({raw_counts['negative'] - excluded['negative']:,} negative; {raw_counts['positive'] - excluded['positive']:,} positive). Non-finite t-test p-values: {len(all_df)-n:,}.", f"- Called differential: {len(sig):,}; up in day 5: {(sig.direction == 'up').sum():,}; down in day 5: {(sig.direction == 'down').sum():,}.", f"- Of called rows, {(sig.fdr < 0.05).sum():,} also have BH FDR < 0.05 (descriptive only).", "", "### Top 10 called features by smallest raw p-value", "", "| Metabolite (MAF name) | m/z | log2(day 5 / day 0) | Raw p | BH FDR | Direction |", "|---|---:|---:|---:|---:|---|"]
for _, r in sig.sort_values(["p_value", "metabolite"], kind="stable").head(10).iterrows():
    report.append(f"| {str(r.metabolite).replace('|', '&#124;')} | {r.mz} | {r.log2_fold_change:.4f} | {r.p_value:.3g} | {r.fdr:.3g} | {r.direction} |")
report += ["", "## Interpretation and limitations", "", "With only three independent biological samples per group, variance estimates and Welch-test p-values are uncertain, outliers may dominate, distributional assumptions cannot be well checked, and multiple testing increases false-positive risk. Raw-p threshold calls are exploratory rather than confirmed discoveries. The BH values help gauge multiplicity but do not replace independent validation. Annotation is putative, cross-mode duplicates are possible, and no batch correction can be independently checked from this snapshot. Biological interpretation of individual compounds should be validated with additional replicates and standards.", "", "Sources: supplied `input/s_MTBLS15855.txt`, both supplied `input/a_*.txt` files, both supplied `input/m_*.tsv` files, and design/protocol fields of supplied `input/i_Investigation.txt`. No published analyses or results were consulted.", ""]
(OUT / "report.md").write_text("\n".join(report), encoding="utf-8")
print(f"MAF rows={sum(raw_counts.values())}; excluded unidentified={sum(excluded.values())}; tested={n}; invalid p={len(all_df)-n}; differential={len(sig)}; up={(sig.direction == 'up').sum()}; down={(sig.direction == 'down').sum()}; FDR<0.05 among called={(sig.fdr < 0.05).sum()}")
print("Mappings:", mapping)
