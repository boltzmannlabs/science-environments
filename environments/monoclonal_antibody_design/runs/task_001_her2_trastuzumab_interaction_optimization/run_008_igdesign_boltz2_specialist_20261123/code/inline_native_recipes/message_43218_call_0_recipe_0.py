import json, shutil, time
from pathlib import Path
RUN = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution/run_002_igdesign_codesign")
OUT = RUN / "raw/ev0_reference_records"
fail = OUT / "attempt_2_missing_msa"
fail.mkdir(exist_ok=True)
shutil.move(str(OUT / "boltz_run_attempt2"), str(fail / "boltz_run_attempt2"))
shutil.move(str(OUT / "ev0_boltz_attempt2.log"), str(fail / "ev0_boltz_attempt2.log"))
(fail / "failure_record.json").write_text(json.dumps({
    "classification": "input_contract_failure (pre-model)",
    "cause": "local boltz requires MSA in input or --use_msa_server; single-sequence FASTA rejected at input processing",
    "evidence": "RuntimeError: Missing MSA's in input and --use_msa_server flag not set (process_input stage; predictions dir empty)",
    "at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    "outcome_state": "no scientific measurement began (input-processing rejection)",
}, indent=2))
print("attempt_2 preserved")
