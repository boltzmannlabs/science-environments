from sci_tools import terminal
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
o=terminal("python3 %s --root %s block --stage CTRL --reason 'Control generation was executed by MAIN via four verified local IgDesign commands under the shared GPU lock, but the frozen plan marked CTRL kind=local so the runtime has no scheduler attempt receipt; a scheduler replay of the identical frozen configs is required for authentic completion evidence.'"%(L,R))
print("block",o["output"][:500])
o=terminal("python3 %s --root %s replace-stage --stage CTRL --file %s/execution/CTRL_replay_stage.json --reason 'Link scheduler-executed replay CTRL_LOCAL_REPLAY of the same four frozen IgDesign configs (identical seeds/settings/outputs/endpoints) after documented original manual execution; no new scientific hypothesis.'"%(L,R,R))
print("replace",o["output"][:1200],o.get("stderr","")[:400])