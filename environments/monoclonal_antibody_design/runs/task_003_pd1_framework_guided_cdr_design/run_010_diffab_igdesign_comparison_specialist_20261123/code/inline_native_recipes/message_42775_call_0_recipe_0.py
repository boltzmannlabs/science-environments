import json
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
# Build MAIN-owned stage plan from the reviewed portfolio G1 graph.
plan = {
  "plan_version": "run004-g1-v1",
  "basis": "workflow_portfolio_run004.json G1 (sha256 dc4c9033...) + phase_review_run004.json READY_WITH_CONDITIONS (e5a578ec...)",
  "workflows": [{
    "id": "G1_diffab_vs_igdesign_matched",
    "hypothesis": "Two mechanistically distinct CDR generators (DiffAb H3+L3 structure+sequence codesign vs IgDesign ESM-2 3B LMDesign fp16 antigen-conditioned) on the identical fixed framework and PD-1 complex produce populations differing in Protenix ipTM, epitope-overlap with the 26-res 4ZQK PD-L1 footprint, and developability flags; secondary predictor concordance (Protenix vs Boltz2).",
    "stages": [
      {"id":"G1.S0_lock_admit","dep":[],"tool":"control","cmd":"adopt /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock as the single heavy-GPU lock; record decision","out":"ledger decision + lock log"},
      {"id":"G1.P0_input_freeze","dep":[],"tool":"sha256sum","cmd":"copy stage0_sequences.fasta (aa5b18a9...) + stage0_complex.pdb (acf76ca9...) into run_004 inputs/; verify bytes","out":"inputs/ + input_manifest.json"},
      {"id":"G1.D1_diffab_arm","dep":["G1.S0_lock_admit","G1.P0_input_freeze"],"tool":"DiffAb design_pdb.py codesign_multicdrs [H_CDR3,L_CDR3]","cmd":"flock -n -E 75 shared_gpu_stage.lock -c 'envs/diffab/bin/python design_pdb.py inputs/stage0_complex.pdb --heavy H --light L -c w3_h3l3_codesign.yml -o out_h3l3_n32 -s 20261123 -b 8 -t h3l3'","seed":"20261123","out":"out_h3l3_n32/ + collected fasta/cdr table"},
      {"id":"G1.D2_igdesign_arm","dep":["G1.S0_lock_admit","G1.P0_input_freeze"],"tool":"IgDesign fp16 6-patch driver","cmd":"flock ... igdesign/bin/python W2/w2_design_driver_run004.py (RUN constant -> run_004 path; seeds 2000..2031 kept)","out":"outputs/w2_samples_raw.csv"},
      {"id":"G1.C1_collect_dedup_gates","dep":["G1.D1","G1.D2"],"tool":"ev_gateseq.py + anarci","cmd":"prior frozen recipe paths (hashes in portfolio)","out":"gateseq.csv + anarci json"},
      {"id":"G1.E1_protenix_screening","dep":["G1.C1"],"tool":"protenix pred seed 101 x5 fair-lock","cmd":"per-record flock; comparators same batch","out":"prot_out per record + scores csv"},
      {"id":"G1.E2_iface_metrics","dep":["G1.E1"],"tool":"ev_iface.py","cmd":"epitope overlap /26, paratope, CDR pLDDT","out":"ev_iface.csv"},
      {"id":"G1.E3_seqmetrics","dep":["G1.C1"],"tool":"ev_seqmetrics.py","cmd":"edit distance vs H965/D12","out":"ev_seqmetrics.csv"},
      {"id":"G1.S1_selection_freeze","dep":["G1.E1","G1.E2","G1.E3"],"tool":"ev_select.py + run004 dual-cap extension","cmd":"both cap readings; freeze timestamp before outcome inspection","out":"shortlist + freeze ts"},
      {"id":"G1.E4_protenix_refinement","dep":["G1.S1"],"tool":"protenix seeds 101,102,103 x5","cmd":"shortlist + comparators; archive screen5 outputs","out":"refinement scores"},
      {"id":"G1.E5_boltz2_concordance","dep":["G1.S1"],"tool":"boltz2_conf.ckpt seed 37 + flock wrap","cmd":"per-record; comparators identical argv","out":"boltz2 scores + concordance"},
      {"id":"G1.R1_assemble_outputs","dep":["G1.E4","G1.E5"],"tool":"MAIN-authored C9 label-guard assembler","cmd":"pd1_results/ five files","out":"pd1_results/"}
    ]
  }]
}
(root/'plan_run004_g1.json').write_text(json.dumps(plan, indent=2)+'\n')
# Research return record for import-return
ret = json.loads((root/'research/phase_review_run004.json').read_text())
print('plan written', (root/'plan_run004_g1.json').stat().st_size)
print('phase_review findings count:', len(ret['findings']), 'blockers:', len(ret['blockers']))