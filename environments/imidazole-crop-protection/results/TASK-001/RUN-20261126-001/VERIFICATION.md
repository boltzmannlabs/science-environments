# Verification evidence

The [archived verification manifest](artifacts/sha256-243e3583aeadc0f5_python_20261126T065227Z_run-20261126-001_gpt-6.2-sol_deliverables11_controls16_dockedpairs54.json) is the byte-preserved output of the original run's `verify.py`, stored at `reference_run/verify.py` in the evidence ZIP inside the [consolidated DOCX](artifacts/sha256-b45c363639867f94_python-docx_20261127T054554Z_run-20261126-001_gpt-6.2-sol_compounds32_evidencefiles2066.docx). The archive also preserves a copy of the manifest at `reference_run/verification.json`. The [provenance record](provenance.json) supplies both SHA-256 digests and the embedded archive location.

## Repeat the repository checks

From the repository root, run this read-only command. It requires Python 3 and uses its standard library.

```sh
python environments/imidazole-crop-protection/scripts/verify_archived_run.py
```

The verifier checks stored filename components and mappings, the configuration and input hashes, all 2,066 embedded file hashes, and the 11 original deliverables against their archived copies. It rechecks the compound identity join, coverage and hold rules, two-seed control gates against stored RMSD and donor distances, 54 candidate pose files against stored scores, and five environmental priorities. A successful run prints the checked counts and exits with status 0.

The verifier applies the two-seed gate thresholds to the RMSD and donor-distance values already recorded in the control CSV. It does not derive either metric from pose coordinates. For candidate poses it reads the stored Vina score annotations directly from the PDBQT files and compares them with the result table. Re-executing the original models and docking would require the historical execution environment and dependencies described in the [original evidence manifest](artifacts/sha256-c31ba7190c1b2fc2_gpt-6.2-sol_20261126T065142Z_run-20261126-001_gpt-6.2-sol_compounds32_targets7.md). The [run record](../../../runs/TASK-001/RUN-20261126-001/run.json) documents which original runtime metadata remain unavailable.
