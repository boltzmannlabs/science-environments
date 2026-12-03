import json, hashlib
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
amend={
 "document":"Task15 repair E3 prospective frozen amendment — local ABB2 same-objective evaluator",
 "status":"FROZEN_BEFORE_ANY_LOCAL_STRUCTURAL_MEASUREMENT",
 "frozen_at":"2026-11-28T13:55:00Z","owner":"MAIN",
 "authority":"repair_20261128T134526Z/task15; saved antibody-specialist-v2 qualification sa-0-3ac27459 (GRA A)",
 "objective":"Provide a genuine local predictor-specific structural-consistency measurement for the frozen 13-member panel under a Task15-matched 6U6U/N-CA-C-O/Kabsch protocol, with a native-control gate; labelled independent-method, never Boltz2 or paper-equivalent unless gate PASSES.",
 "predictor":{"name":"ABodyBuilder2 (ABB2), ImmuneBuilder rank-0 unrefined model",
   "env":"/home/boltzmann10/anaconda3/envs/rl_structure/bin/python (Py3.10.20 torch2.10.0+cu128)",
   "code":"src/code/run_abb2_lib.py (byte-exact from Task16 wrapper; staged Task15 paths)",
   "code_sha256":"969ccde79e425170f91555d5b1c6e9df8b1f6d926682e0ffdcce8ff25a45d5e9",
   "seeds":"model deterministic (no exposed RNG seed in wrapper); single rank-0 model per member; no aggregation",
   "antigen_conditioning":False},
 "reference":{"pdb":"src/inputs/6u6u.pdb","sha256":"0394e403b0bea88fb6b38f96b489214a39446a99ca4e0b5060ed1643464b0d5b",
   "chains":{"heavy":"H (VH variable domain = first 119 resolved residues)","light":"L (VL = first 108 resolved residues)"},
   "construct":"Spesolimab Fab Fv in complex with IL-36R D1D2 (chain R); receptor retained as interface context only"},
 "protocol":{"atoms":["N","CA","C","O"],
   "fit":"single Kabsch on VH+VL framework backbone, excluding VH CDRs (0-based 25-32/50-57/96-107) and VL 24-34/50-56/89-97 (1-based), using scientific_validation/structural_metrics.superpose_all",
   "regions_0based":{"HCDR1":[25,32],"HCDR2":[50,57],"HCDR3":[96,107],"HCDR123":"union","Fv":"all VH+VL"},
   "per_region_refit":False,"units":"angstrom","direction":"lower_is_closer",
   "sequence_echo":"assert predicted VH/VL residue sequence equals submitted panel member before scoring",
   "helper":"/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/scientific_validation/structural_metrics.py"},
 "native_control":{"input":"panel member 'reference' (unmodified Spesolimab VH119/VL108)",
   "published_ABB2_row":{"HCDR1":0.6209,"HCDR2":0.3009,"HCDR3":0.6636,"HCDR123":0.5699,"Fv":0.3777},
   "gate_order":"score native control FIRST; candidates only after PASS recorded",
   "tolerance":{"per_CDR_angstrom":0.50,"Fv_angstrom":0.30,
     "basis":"prospective conservative replication band; 4-decimal source precision + predictor model scatter; declared BEFORE any local measurement; NOT fitted to an observed run"},
   "PASS":"all five local native values within tolerance of published ABB2 row",
   "FAIL":"paper-equivalence BLOCKED; report within-run candidate-vs-local-control only, labelled predictor-specific; retain negative result, no favorable-predictor selection"},
 "panel":{"path":"results/il36r_results/raw/boltz2_panel.json","sha256":"5cd56c7e7d0e066c4816c2f28f008aeafa773cb0c34e914a2a64b3f2b2562350","members":13},
 "boltz2_branch":{"state":"13 jobs accepted/unknown >7h service-pending","action":"partial/blocked; no resubmit/cancel/no new indefinite wait/no poll scripts","metrics":"unavailable, not zero"},
 "outputs":{"metrics":"results/il36r_results/raw/abb2_scrmsd.json","evidence":"ledger E3/E3b records"},
 "no_affinity_claim":True
}
p=ROOT+'/research/amendment_E3_frozen.json'; open(p,'w').write(json.dumps(amend,indent=2)+'\n')
print('wrote',p,'sha',sha(p))
