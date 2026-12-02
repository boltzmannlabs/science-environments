import hashlib, json
from sci_tools import write_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
newsha=hashlib.sha256(open(root+'/code/run_igdesign_mmap.py','rb').read()).hexdigest()
p=root+'/research/runner_compatibility_amendment.md'
write_file(p, f"""# Prospective interface-compatibility amendment (runner hash only)

Frozen runner hash in PREP evidence/plan: `54adb4432aaec335e37c87335ce7ee46195a5ba33406cb9394eff8e1c1693831`.
Observed failure 2026-11-28: `_pickle.UnpicklingError: Weights only load failed ... GLOBAL omegaconf.dictconfig.DictConfig` under torch 2.15 (env `igdesign`), where `torch.load` defaults to `weights_only=True` since 2.6.

Amendment: in `code/run_igdesign_mmap.py` only, add `kwargs["weights_only"] = False` to the existing `torch.load` patch for this trusted local Lightning checkpoint. New runner sha256: `{newsha}`. This is an interface/transport fix, NOT a scientific parameter change: model version, checkpoint, masks, sampling budget, seeds, temperatures, dtype and evaluation settings are unchanged from `STAGE_MANIFEST.md`. The validated sibling task-014 runner uses the identical fix. The failed attempt log is preserved at `logs/gen_hcdr3_only.log` (OOM attempt preserved earlier in the same file's history via the ledger note).

No previously validated output was overwritten; generation results.csv did not exist at the time of this repair.
""")
print('new sha',newsha)
