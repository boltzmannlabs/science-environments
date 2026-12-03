# Masked-Input Rebuild Plan — fresh campaign task_004 (for MAIN execution)

Worker: antigen-researcher-v2 (sa-0-77c7d46a). Date: 2026-11-20 UTC.
Status: plan (rebuild+re-verify required; **never copy prior masked outputs/gate**).

## 1. Exact mask selection (verified facts from MAIN intake; do not re-verify)
- Chain: **C (heavy)**, numbering **IMGT** (RAbD test.json pre-numbered entry).
- Region: **CDR-IMGT H3 = positions 105–117**, including insertion codes
  **111A, 111B, 111C, 112A, 112B, 112C** → full token list
  `105,106,107,108,109,110,111,111A,111B,111C,112,112A,112B,112C,113,114,115,116,117`
  = **19 residues, 155 atom rows** (prior audited run).
- Mask format: **coordinates-removed** — delete ALL ATOM/HETATM rows for chain C
  residues with position 105–117 (any insertion code); **every other byte unchanged**
  (order-preserving subset). No residue-name rewriting, no renumbering, no reformatting.

## 2. What is preserved (and how)
- **Unmasked residues:** all chain C positions outside 105–117, all of chains B (light)
  and A (antigen), all waters/glycans (NAG/HOH) — byte-exact, because the operation is a
  pure row filter.
- **Pairing:** heavy C / light B remain in one file in original poses; chain B untouched.
- **Chain boundaries:** no TER/chain edits; C/B/A segments keep original byte layout.
- **Construct markers:** LCAT chain A residue 4 = PHE, 5 = ASP (L4F/N5D) must survive —
  guaranteed by row-filter, asserted by gate.

## 3. Rebuild procedure (fresh provenance)
Reference procedure (audited 2026-11-19, gate all-pass):
`/home/boltzmann10/MONOCLONAL_SUBAGENT/task_004_lcat_reference_fab_cdrh3_reconstruction/runs/masked_input/build_masked_input.py`
→ adapt for fresh run:
1. **Source = current** `/home/boltzmann10/lcat_task004/5BV7.pdb`
   (sha256 `1dcf9fb069162547fe3cef527af3e82692f35f50a9a4a92d99392052bf8cc905`).
   ⚠️ The prior script reads an **IMGT-numbered dataset PDB** (`research/sources/dataset_5bv7.pdb`,
   sha `bfaa5a0e...`) — the deposited 5BV7.pdb has **no insertion codes** (verified: chain C
   insertion list empty). If the fresh campaign lacks a copy of the IMGT-numbered source,
   first re-derive it (RAbD test.json IMGT numbering / ANARCI renumber of chain C) and record
   its sha256; **do not** mask the deposited-numbering file expecting 111A–C/112A–C tokens.
2. Update constants: SRC (IMGT-numbered fresh source), RABD
   (`/home/boltzmann10/lcat_task004/abflow_data/datasets/RAbD/test.json`, sha
   `2d5ef8b569aa265b786b749be25496aee49144c412686c6016d1c471c084acd9`), MASKED/GATE paths
   under
   `/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/task_004_lcat_reference_fab_cdrh3_reconstruction/runs/masked_input/`.
   Update `EXPECTED_SRC_SHA` to the fresh IMGT source's hash (keep the prior hash only if
   that exact file is re-verified and reused by copy — record which).
3. Run script (writes masked PDB + gate JSON atomically in one pass; no sequences written).
4. Retain script copy + gate JSON in the fresh run directory (provenance).

## 4. Verification gates (re-run gate JSON; all must pass)
From the audited gate structure, checks:
- source sha256 matches recorded expectation (fresh provenance chain).
- chains A/B/C present.
- antigen L4F (res4 PHE) and N5D (res5 ASP) preserved.
- heavy C IMGT-like numbering; 105 and 117 both present.
- mask removed exactly the H3 atom rows (ordered-subset + row-count match).
- post-mask: **zero** chain-C 105–117 atom rows remain.
- chain mapping matches RAbD test.json (heavy=C, light=B, antigen=[A], imgt, pre_numbered).
- all other bytes unchanged.
**Hard expectations:** `residue_count_removed = 19`; `atom_rows_removed = 155`
(155 may legitimately differ if source differs — investigate before accepting; 19 is fixed);
insertion codes found = 111A–C/112A–C; `all_checks_pass = true`.

## 5. Leakage control (generation-facing)
- Masked PDB contains **no** CDR-H3 residues → no sequence/coordinate leakage by construction.
- Generation agents receive only the masked file; **never** the native complex, native
  CDR-H3 sequence (withheld; lives only in MAIN intake record, not inline here),
  loop pose or ranking hints until candidate freeze (task constraint 1/3).
- Keep the fresh gate JSON + hashes alongside; freeze discipline identical to prior run:
  only position tokens/counts recorded in outputs, never residue identities.

## 6. Open item for MAIN
- Confirm existence/hash of an IMGT-numbered chain-C source for the fresh campaign
  (RAbD dataset copy); if absent, renumber first (ANARCI/IMGT) and verify insertions
  111A–C/112A–C appear before masking. Blocker-free otherwise.
