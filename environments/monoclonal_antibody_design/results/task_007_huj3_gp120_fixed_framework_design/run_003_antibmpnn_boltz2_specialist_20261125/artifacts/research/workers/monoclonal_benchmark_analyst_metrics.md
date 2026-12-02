# Metric definitions + comparability protocol — task_007_huj3_gp120_fixed_framework_design

Worker: monoclonal-benchmark-analyst (research output 4 of 5). Definitions and protocol only — NO benchmark computation performed. The arithmetic cross-checks below re-derive already-reported values from statically-read source constants to verify definitional capture; MAIN owns all actual calculations through the real peptides 0.5.0 library.

Task/run/phase: task_007_huj3_gp120_fixed_framework_design / run 20261124_144106_4b9a2f / research.

---

## 0. Provenance of every definition below

| Source | Path | Content used | sha256 |
|---|---|---|---|
| peptides 0.5.0 package source (igdesign conda env, static read; library never executed) | `/home/boltzmann10/anaconda3/envs/igdesign/lib/python3.11/site-packages/peptides/__init__.py` | `profile()` L896–957; `charge()` L1204–1311; `physical_descriptors()` L2576–2598; `PhysicalDescriptors` L314–346 | not hashed (read-only reference) |
| peptides 0.5.0 coefficient tables | `/home/boltzmann10/anaconda3/envs/igdesign/lib/python3.11/site-packages/peptides/tables/__init__.py` | `PK` L4–18 (Lehninger L10–11); `CHARGE['sign']` L87–88; `PHYSICAL_DESCRIPTORS` L253–260 | not hashed (read-only reference) |
| package identity | `/home/boltzmann10/anaconda3/envs/igdesign/lib/python3.11/site-packages/peptides-0.5.0.dist-info/METADATA` | Name: peptides, Version: 0.5.0 | not hashed (read-only reference) |
| Benchmark reference (published Fig 2c values + prior local workflow tables + evaluation criteria) | `/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_007_huj3_gp120_fixed_framework_design/reference.md` | all tables and Evaluation Criteria | ec40c5d5493c32320561c17d6f7704cf343f91c0b1bf0f660acd5400f7516b94 |
| Task definition | `/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_007_huj3_gp120_fixed_framework_design.md` | Design Constraints, Evaluation Metrics L47–57 | not hashed (read-only reference) |

Note on benchmark layout: the task_007 benchmark directory contains a single `reference.md` that already embeds the prior local workflow comparison tables (CDR1 via AntiBMPNN, CDR3 via ProteinMPNN, peptides 0.5.0 descriptors, Boltz-2 ipTM/pTM) and the Evaluation Criteria; no separate `comparison.md` file exists for task_007. That merged file is the comparison-convention source of record for this task.

An identical `peptides-0.5.0` install also exists in the `mlfold` env (`/home/boltzmann10/anaconda3/envs/mlfold/lib/python3.11/site-packages/peptides/`). MAIN must record which env actually executes the calculations.

Parent sequence (bare, no whitespace/newline) sha256 re-verified this session: `ce830e00d9e6a76c1cffa87f4b1665ee8e654672d23029f604edc132044b5797`, length 121:

```
EVQLVESGGGLVQPGGSLRLSCAASGSIFNQYAMAWFRQAPGKEREFVAGMGAVPHYGEFVKGRFTISRDNSKNTVYLQMNSLRAEDTAVYYCARSKSTYISYNSNGYDYWGQGTLVTVSS
```

---

## 1. PD1 / PD2 — operational definitions (peptides 0.5.0)

**API**: `peptides.Peptide(segment_string).physical_descriptors()` → `PhysicalDescriptors(pd1, pd2)` (`__init__.py` L2576–2598).

**Computation** (exact implementation semantics):
1. `profile(table, window=1)` maps each residue of the segment to its per-residue coefficient from `tables.PHYSICAL_DESCRIPTORS['PD1']` (resp. `'PD2'`) — window 1, no smoothing (`__init__.py` L896–957).
2. `physical_descriptors()` sums the per-residue values and divides by the segment length (`_sum(p) / len(self)`, L2597). **Aggregation = arithmetic mean over all residues of the exact segment string. Normalization = division by segment length only; no other normalization, weighting or standardization step exists in the code path.**
3. Unknown/nonstandard characters would take `profile` default 0.0 but still count in the length denominator; all task segments are standard 20-aa letters, so this does not arise.

**Coefficient tables** (verbatim from `tables/__init__.py` L253–260; scientific origin: Barley, Turner & Goodacre, JCIM 2018, 58(2):234–43, doi:10.1021/acs.jcim.7b00488 — PCA-derived physical descriptors improving on Z-scales/MS-WHIM/T-scales after correcting Met/Asn/Trp hydrophilicity per Feng et al. 2012):

| AA | PD1 | PD2 | | AA | PD1 | PD2 |
|---|---:|---:|---|---|---:|---:|
| A | −2.90 | −1.03 | | L | 0.52 | −1.40 |
| R | 2.41 | 1.31 | | K | 0.92 | 1.23 |
| N | −0.68 | 0.79 | | M | 0.92 | −1.42 |
| D | −0.92 | 1.23 | | F | 2.22 | −1.47 |
| C | −1.89 | 0.15 | | P | −1.25 | −0.64 |
| Q | 0.36 | 1.09 | | S | −2.36 | 0.38 |
| E | 0.16 | 1.28 | | T | −1.19 | 0.28 |
| G | −4.04 | 0.01 | | W | 4.28 | −0.18 |
| H | 0.83 | 1.15 | | Y | 2.75 | −0.18 |
| I | 0.51 | −1.32 | | V | −0.65 | −1.27 |

**Units / scale**: dimensionless signed descriptor units (PCA component loadings). PD1 is *related to residue volume* (more positive = bulkier side-chain character: W +4.28 > Y +2.75 > F +2.22 > R +2.41 …; G −4.04 smallest). PD2 is *related to hydrophilicity* (more positive = more hydrophilic: D/E/K/R/Q/N positive; F/M/L/I/V negative). **PD1 is NOT a geometric molecular volume in Å³ and PD2 is NOT a Kyte–Doolittle hydropathy sum** — they are signed principal-component descriptors; the task/benchmark explicitly requires this distinction be preserved.

**Sign convention**: signed as tabulated; differences inherit the sign (Δ = candidate − parent).

---

## 2. PD3 — net charge at pH 7.4 (peptides 0.5.0)

**API**: `peptides.Peptide(segment_string).charge(pH=7.4, pKscale="Lehninger")` (`__init__.py` L1204–1311). The library default is `pH=7.0` — the benchmark requires pH 7.4, so **pH must be passed explicitly**; `pKscale="Lehninger"` is the library default and is the scale consistent with every value in the benchmark reference (verification in §4).

**Computation** (exact implementation semantics, Henderson–Hasselbalch form per Moore 1985):
- Per residue: `charge_i = sign_i / (1 + 10^(sign_i·(pH − pKa_i)))`, summed over the segment.
- `sign` table (`CHARGE['sign']`, L87–88): R, H, K = +1; D, E, C, Y = −1; all other residues 0 (contribute exactly 0).
- Lehninger pKa (`PK['Lehninger']`, L10–11): C 8.18, D 3.65, E 4.25, H 6.00, K 10.53, R 12.48, Y 10.07; termini nTer 9.69, cTer 2.34.
- **Terminal groups are included** because they are present in the scale (L1304–1308): N-terminus `+1/(1+10^(pH−9.69))`, C-terminus `−1/(1+10^(2.34−pH))`. At pH 7.4 these contribute ≈ +0.9998 and ≈ −1.0000. **The extracted segment is therefore treated as an isolated peptide with charged termini — this is the verified convention; omitting termini would shift PD3 by ≈ +2 and is NOT the benchmark convention.**
- Units: elementary charge (e). Sign: net charge, positive = cationic.

**Whole-antibody scope caveat**: `Peptide(full_121_aa).charge(pH=7.4)` likewise charges the sequence N-terminus (Q1) and C-terminus (S121). This is a sequence-level theoretical value; the folded VHH's actual terminal states (e.g. possible N-terminal processing) are not modeled. Label it as such.

**Alternative scales exist** (Dawson, Solomon, Bjellqvist, Sillero, EMBOSS, Stryer, Rodwell, Murray — L4–18) and give different PD3 values; switching scale breaks comparability (see §5).

---

## 3. Segment scoping rules (one-based, on the sha256-verified 121-aa parent)

Scopes are extracted as inclusive one-based substrings of the candidate/parent full sequence and each treated as an isolated peptide string fed to the same API calls. Position → parent residue map (re-verified this session): 26 G, 27 S, 28 I, 29 F, 30 N, 31 Q, 32 Y, 33 A; 94 A, 95 R, 96 S, 97 K, 98 S, 99 T, 100 Y, 101 I, 102 S, 103 Y, 104 N, 105 S, 106 N, 107 G, 108 Y, 109 D, 110 Y.

| Scope ID | Segment | One-based positions | Parent residues | Status |
|---|---|---|---|---|
| S1 `CDR1_full` | CDR1 analysis segment = edit mask (mask covers the whole segment) | 26–33 (8 aa) | `GSIFNQYA` | required |
| S2 `CDR3_mask` | CDR3 edit mask only, positions extracted in ascending position order | {97, 101, 103, 104, 105, 106} (6 aa) | `KIYNSN` | required, reported separately |
| S3 `CDR3_full` | full CDR3 analysis segment | 94–110 (17 aa) | `ARSKSTYISYNSNGYDY` | required, reported separately |
| S4 `whole_ab` | whole antibody chain | 1–121 (121 aa) | full parent | optional; must be labelled `whole_antibody` wherever shown |

Mask anatomy within CDR3 (fixed-framework contract): editable {97, 101, 103–106} = K, I, Y, N, S, N; protected 98–100 = `STY` (never editable); fixed 94–96 = `ARS`, 102 = `S`, 107–110 = `GYDY`. Candidates retain length 121 and parent identity at every non-mask position; any out-of-mask change invalidates the candidate before property comparison (construct identity is a precondition for endpoint comparability, not a property result).

For candidates, S2 extracts the same one-based positions {97, 101, 103, 104, 105, 106} from the candidate sequence in the same ascending order (substitutions only; position count fixed at 6). S1 for candidates = positions 26–33 of the candidate.

**S2 values are never numerically compared with S3 values or with published Fig 2c values** (different residue sets); S2 isolates the edited positions' descriptor contribution only.

---

## 4. Definitional verification (cross-check of transcribed constants, not benchmark computation)

Re-deriving PD1/PD2/PD3 purely from the transcribed tables/formulas above (plain arithmetic; the peptides library itself was NOT executed) reproduces, to the 4 decimal places displayed:

| Row | PD1 | PD2 | PD3 (pH 7.4, Lehninger, termini charged) |
|---|---:|---:|---:|
| reference.md parent CDR1 `GSIFNQYA` (reported −0.5175 / −0.2162 / −0.0072) | −0.5175 ✓ | −0.2162 ✓ | −0.0072 ✓ |
| reference.md parent CDR3 `ARSKSTYISYNSNGYDY` (reported −0.2947 / +0.2406 / +0.9858) | −0.2947 ✓ | +0.2406 ✓ | +0.9858 ✓ |
| reference.md published Fig 2c row 1 `ARSKSTYLSRDSSGYDY` (reported −0.4271 / +0.3253 / +0.9881) | −0.4271 ✓ | +0.3253 ✓ | +0.9881 ✓ |

Conclusions: (i) the definitions in §1–§2 capture the exact convention behind every descriptor value in the benchmark reference; (ii) the published Fig 2c values follow the *same* peptides-0.5.0 convention (segment arithmetic mean; charge at pH 7.4, Lehninger, terminal groups charged) — so Fig 2c juxtaposition is same-quantity, while remaining sequence-mismatched (§5). MAIN must still compute all values with the actual library; this section only validates the definitions handed to MAIN.

---

## 5. Comparability rules

### 5.1 Legitimate comparisons

1. **Within-task, parent-matched (primary endpoint)**: candidate vs freshly calculated parent, same tool (peptides 0.5.0), same scope (S1/S2/S3/S4 separately), same conditions (pH 7.4, `pKscale="Lehninger"`, termini charged, arithmetic-mean aggregation). Difference Δ = candidate − parent, reported per endpoint per scope per candidate. No favorable cutoff: PD1/PD2/PD3 deltas are reported as signed numbers with no direction labeled beneficial (no declared objective).
2. **vs published Fig 2c (Sun et al., AntiBMPNN, Adv Sci 2025, doi:10.1002/advs.202504278, Fig 2c + Table S1)**: **labelled juxtaposition only**. Permitted: displaying our scope-S3 values beside published rows with method and sequence labels, and stating that conventions match (§4). Not permitted: describing it as replication, matching, or improvement — the published top cluster `ARSKSTYLSRDSSGYDY` and our candidates/parent are different sequences, so no matched-replication claim exists; a Fig 2c row value must never be assigned to one of our candidates.
3. **vs the prior local workflow tables inside reference.md**: METHOD precedent only (establishes the convention this protocol formalizes). Under input isolation, prior designed candidate sequences, historical rankings and precomputed outcome tables are not consulted during generation/selection; generated outputs are frozen before independent evaluation.

### 5.2 NOT legitimate (each breaks comparability)

- **Cross-tool raw values**: e.g. Biopython `ProtParam`/`IsolectricPoint.charge_at_pH`, EMBOSS or Expasy pKa sets, or any non-peptides volume/hydropathy measure compared numerically against peptides-0.5.0 values. If an alternative tool is ever used, its values form a separate endpoint and parent AND candidates must all be recomputed under that one convention.
- **pKa-scale or terminal-treatment switch**: another `pKscale`, or computing PD3 without nTer/cTer terms (≈ +2 shift at pH 7.4), is a different quantity.
- **pH mismatch**: pH 7.0 (library default) vs the benchmark's 7.4.
- **Mismatched segments/scopes**: S2 vs S3 vs S1 vs S4 values compared to each other; our segment-scope value compared to a published full-CDR3 value as if equivalent; CDR1-scope vs CDR3-scope.
- **Favorable-cutoff assumptions**: declaring any PD1/PD2/PD3 sign or magnitude "improved" without a declared objective; collapsing the three endpoints into a composite score; treating confidence/structure scores as property evidence.
- **Score-family mixing**: AF3 `ranking_score` is not Boltz-2 `ipTM`/`pTM`; no numerical substitution or cross-predictor ranking (outside PD1–3 scope but co-reported in the same benchmark file).
- **Stale parent**: reusing parent values transcribed from reference.md instead of the fresh same-run parent calculation for Δ.

### 5.3 Reporting protocol (binding for MAIN's execution)

1. Parent freshly calculated in the same run/batch, identical code path and parameters as candidates; Δ = candidate − parent.
2. Report all three endpoints for each required scope separately (S1, S2, S3; S4 optional, labelled `whole_antibody`); per-candidate raw values plus deltas.
3. Missing values recorded as missing with reason — never as 0; a scope/endpoint not computed is `unavailable`, not failure or a favorable zero.
4. Keep categories separate in every table: `computed` (this task's actual calculations), `source_reported` (published Fig 2c; prior-workflow rows in reference.md), `measured_experimental` (none exist for this task), `unavailable`.
5. Record with every result: method + version (`peptides==0.5.0`), parameters (pH 7.4, pKscale Lehninger, terminal treatment, mean-over-segment aggregation), scope definition with one-based boundaries, full-sequence sha256, conda env identity, and raw-output artifact path.
6. Validity gate precedes property comparison: length-121, in-mask-only edits, protected 98–100 = `STY` intact; violations exclude the candidate before PD1/PD2/PD3 evaluation.
7. Input isolation: no consultation of prior candidates/rankings/precomputed outcome tables during generation/selection; evaluation only after outputs are frozen.

---

## 6. Uncertainties

- The published Fig 2c values were verified only against the row-1 sequence as transcribed in benchmark reference.md; the primary publication/supplement (Sun et al. 2025, Fig 2c/Table S1) was not re-fetched this session. The 4-dp agreement is strong evidence of convention identity but the publication itself remains the authoritative source for the remaining nine rows.
- Terminal-group convention was inferred from exact numerical reproduction (all three verified rows include termini); the peptides API exposes no switch for it under a scale that defines nTer/cTer, so this is deterministic, but it is inference from reproduction rather than a statement in the paper.
- peptides 0.5.0 is installed in both `igdesign` and `mlfold` envs (same version); which env MAIN executes in must be recorded with the results.
