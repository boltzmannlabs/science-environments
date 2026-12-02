import json
from pathlib import Path

RUN = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution/run_002_igdesign_codesign")
OUT = RUN / "raw/ev0_reference_records"

# Preserve the failed attempt evidence
import shutil, time
fail_dir = RUN / "raw/ev0_reference_records/attempt_1_invalid_fasta"
fail_dir.mkdir(exist_ok=True)
shutil.move(str(OUT / "boltz_run"), str(fail_dir / "boltz_run"))
shutil.move(str(OUT / "ev0_boltz.log"), str(fail_dir / "ev0_boltz.log"))
(fail_dir / "failure_record.json").write_text(json.dumps({
    "classification": "input_format_failure",
    "cause": "boltz FASTA parser requires 'chain_id|entity_type' record headers; plain names rejected before any model compute",
    "evidence": "ValueError: Invalid record id: HER2 (parse-time, 0 GPU compute; progress bar shows 1/1 parsed at 139 it/s)",
    "at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    "outcome_state": "no scientific measurement began (parse-time rejection)",
}, indent=2))

# Corrected fasta with chain|entity headers, preserving chain order [HER2, VH, VL]
cands = json.load(open(RUN / "inputs/candidates_verified.json"))
HER2 = json.load(open(RUN / "inputs/her2_seqres.json"))["HER2_607"]
REF_VH = cands["reference"]["VH"]; REF_VL = cands["reference"]["VL"]
fa = OUT / "reference_trimer.fasta"
fa.write_text(">C|protein\n" + HER2 + "\n>H|protein\n" + REF_VH + "\n>L|protein\n" + REF_VL + "\n")
print("fasta rewritten:", fa.read_text().count(">"), "records; attempt_1 archived")
