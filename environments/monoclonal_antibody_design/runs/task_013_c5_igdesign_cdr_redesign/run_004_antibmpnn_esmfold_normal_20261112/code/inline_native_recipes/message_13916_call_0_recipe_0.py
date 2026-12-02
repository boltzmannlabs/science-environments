import json

outdir = '/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_013_c5_igdesign_cdr_redesign'

metrics = {
  "task_id": "task_013_c5_igdesign_cdr_redesign",
  "generated": "2026-11-13",
  "design_run": {
    "tool": "AntiBMPNN (Boltzmann platform)",
    "model": "antibmpnn_020, temperature 0.1, backbone noise 0.0, seed 37",
    "input_structure": "PDB 5I5K-derived eculizumab Fab–C5 complex (chains H, L, A)",
    "scopes": {
      "HCDR3_only": {"doc_id": "6af6b1203faf01920dce5b21", "positions_designed": "H:97-111", "sequences": 100},
      "HCDR123": {"doc_id": "6af6b13e3faf01920dce5b2c", "positions_designed": "H:26-33,51-58,97-111", "sequences": 100}
    },
    "constraint_checks": {
      "VL_identical_to_reference": "200/200",
      "VH_length_preserved": "200/200",
      "edits_confined_to_declared_mask": "200/200",
      "unique_VH_sequences": "159/200"
    }
  },
  "evaluation": {
    "AAR": {
      "definition": "per-CDR amino-acid recovery = fraction of identical positions vs native CDR (length mismatch => 0)",
      "new_run_HCDR3_only": {"n": 100, "HCDR3_1shot_mean": 0.3480, "HCDR3_best_of_100": 0.6000},
      "new_run_HCDR123": {"n": 100, "HCDR1_1shot_mean": 0.6250, "HCDR2_1shot_mean": 0.6975, "HCDR3_1shot_mean": 0.3300,
                            "HCDR1_best": 0.6250, "HCDR2_best": 1.0000, "HCDR3_best_of_100": 0.5333},
      "benchmark_reference_from_released_CSV": {
        "HCDR3_only_1shot": 0.4828, "HCDR3_only_best_of_62": 0.5333,
        "HCDR123_1shot_H3": 0.4776, "HCDR123_1shot_H1": 0.6250, "HCDR123_1shot_H2": 0.7500, "HCDR123_best_of_67_H3": 0.5333
      }
    },
    "scRMSD": {
      "definition": "CA-atom RMSD (Angstrom) after Kabsch superposition on framework (VH non-CDR + all VL), reference = Boltz2 prediction of native Fv; identical protocol for reference and candidates",
      "predictor": "Boltz2 (boltz-structure-prediction)",
      "reference_self_check": 0.0,
      "candidates": {
        "h3only_s087": {"H1": 0.333, "H2": 0.302, "H3": 1.896, "Fv": 0.598},
        "h3only_s063": {"H1": 0.309, "H2": 0.179, "H3": 1.590, "Fv": 0.479},
        "h3only_s005": {"H1": 0.429, "H2": 0.427, "H3": 1.927, "Fv": 0.650},
        "h123_s085": {"H1": 0.115, "H2": 0.155, "H3": 1.749, "Fv": 0.533},
        "h123_s007": {"H1": 0.164, "H2": 0.467, "H3": 2.223, "Fv": 0.635},
        "h123_s015": {"H1": 0.439, "H2": 0.266, "H3": 1.777, "Fv": 0.542}
      },
      "benchmark_predictors": ["ABB2", "ABB3", "ABB3-LM", "ESMFold"],
      "note": "Benchmark scRMSD uses ABB2/ABB3/ABB3-LM/ESMFold; our run uses Boltz2. Values not directly comparable to benchmark numbers; reported for structural consistency screening only."
    }
  },
  "benchmark_status": {
    "AAR": "computed for new run and transcribed for benchmark reference",
    "best_of_100_exact": "not reproducible from released CSV (62/67 samples released, not 100)",
    "binding_KD": "not measurable in silico (benchmark uses experimental SPR/BLI data)"
  },
  "unresolved": [
    "Best-of-100 AAR for the benchmark run (only 62/67 samples released)",
    "Experimental KD/binder classification (requires wet-lab SPR/BLI)",
    "Benchmark scRMSD recomputation with ABB2/ABB3/ABB3-LM/ESMFold predictors (not available on this platform)"
  ]
}
json.dump(metrics, open(f'{outdir}/metrics.json', 'w'), indent=1)
print("wrote metrics.json")
