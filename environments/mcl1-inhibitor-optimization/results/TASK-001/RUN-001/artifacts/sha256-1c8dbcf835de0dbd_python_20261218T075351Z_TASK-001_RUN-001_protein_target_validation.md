# Protein Target Verification — Human MCL1 (UniProt Q07820)

## 1. The Boltzmann warning

During the `global_ic50` upload/submission the Boltzmann service returned:

> "SEQUENCES: protein semantics are not verified by the generic CSV parser."

This is a caveat about the generic CSV parser's ability to parse amino-acid
sequence semantics, NOT a claim that the sequence is wrong or that the job
failed. It is a partial-validation warning, not an error.

In this study the user explicitly approved proceeding with the best-effort
submission (both at upload and at submit time), so both calls were repeated
with `allow_partial_validation=true` and were accepted. No protein sequence
content was corrected, modified, or replaced in that step.

## 2. What was verified independently (this validation phase)

### 2a. Sequence identity and length

- The local sequence file `mcl1_sequence.fasta` was used for the Boltzmann
  submission and is byte-identical to the remote UniProt sequence
  (`rest.uniprot.org/uniprotkb/Q07820.fasta`).
- The concatenated sequence (whitespace/newlines stripped) is exactly 350
  amino acids.
- The UniProt REST API confirms:
  - Entry: `sp|Q07820|MCL1_HUMAN` (UniProtKB reviewed / Swiss-Prot)
  - Protein name: induced myeloid leukemia cell differentiation protein
    Mcl-1
  - Organism: Homo sapiens (OX=9606)
  - Gene: MCL1 (HGNC:6943)
  - Sequence length: 350 residues
  - Sequence first 5 aa: MFGLK
  - Sequence last 5 aa: AYLIR

### 2b. Sequence integrity

- No unknown residues (all valid 20-aa symbols).
- All submit-time sequences are internally consistent: the single unique
  350-aa sequence appears in `boltzmann_ic50_input.csv` and matches the fasta
  exactly (verified by string comparison).

### 2c. What Boltzmann did NOT verify

- Boltzmann did NOT independently confirm that the `SEQUENCES` column
  corresponds to human MCL1 (Q07820). It did NOT parse amino-acid identity
  or the user's intended target name, and its job result does not carry any
  "verified target identity" annotation. This is precisely the warning the
  generic parser reported, and it has not been cleared.

### 2d. What remains unverified

- The precise structural alignment/domain assignment in the input is not
  confirmed by Boltzmann. The sequence was provided as raw amino acids and
  was not checked for any particular isoform or truncation of the chain.
- The FASTA file includes the header line `>sp|Q07820|MCL1_HUMAN ...`; the
  Boltzmann submission used the sequence lines only (without the header) in
  the `SEQUENCES` column. At the submit time, no isoform selection was made.
- No PDB structure was loaded in the Boltzmann prediction — global_ic50 is a
  global QSPR prediction that uses sequence and molecule features, not a
  docking step.

## 3. Status of the warning

- The warning is **not fully resolved**. It is exactly the same message the
  Boltzmann service produced, and no Boltzmann flag, feature, or API call in
  this project independently verified the protein semantics.
- This is documented as an unresolved item. No claim of target identity
  confirmation is made beyond what the user and the UniProt database support.
- What CAN be said: the sequence used in the Boltzmann submission matches the
  human MCL1 (Q07820) canonical sequence exactly (string-level check against
  the UniProt REST API in this validation phase). That is a database-level
  identity check, not a Boltzmann-verified one.

## 4. What a fully validated target would require

To claim target validation with full confidence we would need:
- A Boltzmann flag or field indicating target-identity confirmation (not
  available in this result).
- A manual review of the AA sequence for a specific isoform or chain segment
  (not done in this project).
- A structural reference (e.g., PDB file) to confirm the input is relevant to
  the known three-dimensional MCL1 fold (not used by the prediction model).

## Verdict

The Boltzmann warning is **not cleared**. It is an acknowledged partial-
validation flag, not a hard error. The sequence is consistent with the human
MCL1 target at the UniProt identity level only.
