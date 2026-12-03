import os, json, hashlib, time

task_dir = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
RUN = "run_001_huj3_cdr_fixed_framework_design"
run_dir = os.path.join(task_dir, RUN)
for sub in ["01_preparation", "02_generation", "03_validity", "04_properties", "05_structures", "logs", "raw"]:
    os.makedirs(os.path.join(run_dir, sub), exist_ok=True)

# Frozen pre-declaration set (declared BEFORE any generation results exist)
parent = "EVQLVESGGGLVQPGGSLRLSCAASGSIFNQYAMAWFRQAPGKEREFVAGMGAVPHYGEFVKGRFTISRDNSKNTVYLQMNSLRAEDTAVYYCARSKSTYISYNSNGYDYWGQGTLVTVSS"

declaration = {
    "declared_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    "declared_before_any_generation_results": True,
    "parent_sequence_sha256": hashlib.sha256(parent.encode()).hexdigest(),
    "parent_length": 121,
    "segments": {
        "S1_cdr1_full_26_33": {"start": 26, "end": 33, "parent": "GSIFNQYA"},
        "S2_cdr3_mask": {"positions": [97, 101, 103, 104, 105, 106], "parent": "K,I,Y,N,S,N"},
        "S3_cdr3_full_94_110": {"start": 94, "end": 110, "parent": "ARSKSTYISYNSNGYDY"},
        "S4_whole_antibody_optional": {"start": 1, "end": 121, "label": "whole_antibody (optional, clearly labelled)"}
    },
    "edit_masks": {
        "G1_cdr1": [26,27,28,29,30,31,32,33],
        "G2_G3_cdr3": [97,101,103,104,105,106]
    },
    "protected_positions": {"cdr3_internal_98_100": ["S98","T99","Y100"], "all_non_mask_positions": "byte-identity to parent"},
    "generation_budget_per_graph": {"num_seq_per_target": 1000, "batch_size": 10, "sampling_temp": 0.1, "backbone_noise": 0.0, "seed": 37},
    "checkpoints": {
        "antibmpnn_020_pt_sha256_prefix": "3c1fbfae7d10654fcf53",
        "proteinmpnn_vanilla": "v_48_020 (path /home/boltzmann10/agent_sci_boltpro_errors_tools/thermompnn/vanilla_model_weights)"
    },
    "property_endpoints": {
        "engine": "peptides==0.5.0 (envs/igdesign and envs/mlfold, byte-identical)",
        "PD1": "Peptide(segment).physical_descriptors()['PD1'] (volume-related physical-descriptor component; signed, not A^3)",
        "PD2": "Peptide(segment).physical_descriptors()['PD2'] (hydrophilicity-related component; signed, not Kyte-Doolittle)",
        "PD3": "Peptide(segment).charge(pH=7.4, pKscale='Lehninger') elementary-charge units, termini charged",
        "aggregation": "mean over segment residues (physical_descriptors returns segment mean)"
    },
    "selection_rule": {
        "objective": "minimal-perturbation shortlist construction ONLY (no favorable PD cutoff, no direction claimed beneficial)",
        "rule": "per-graph rank aggregation of ascending |dPD1|, |dPD2|, |dPD3| vs fresh in-batch parent (scope S1 for G1, S3 for G2/G3); average ranks; take 5 smallest; ties broken by fewer in-mask substitutions then generation order",
        "fallback": "if cross-endpoint aggregation judged non-compliant: first 5 unique valid candidates labelled not property-ranked"
    },
    "controls": [
        "C1 parent recomputed fresh in same compute_pd.py batch; deltas only vs this parent",
        "C2 no-design control: parent through validity gate must yield exactly zero deltas",
        "C3 per-generator parent in-mask segment recovery count over 1000 samples (reported, no threshold)",
        "C4 mask-compliance validity gate: length 121, in-mask-only edits, 98-100 STY intact, framework byte-identity, dedupe with counts",
        "C5 calculator self-test reproduces hand-derived parent values (GSIFNQYA -0.5175/-0.2162/-0.0072; ARSKSTYISYNSNGYDY -0.2947/+0.2406/+0.9858) to 4dp before accepting outputs",
        "C6 freeze gate: parent model frozen (sha256) before generation",
        "C7 input isolation: outputs hashed/frozen before evaluation"
    ],
    "benchmark_comparability": "published Fig 2c PD values (peptides-convention) are labelled juxtaposition only (different sequences); AF3 ranking_score never substituted by Boltz-2 ipTM/pTM/pLDDT; all reported deltas are our-candidate minus our-fresh-parent",
    "provenance": "declaration frozen from research returns (WS-004, BA-001..BA-007, TS-05, ER-verified) before execution"
}

p = os.path.join(run_dir, "01_preparation", "predeclaration.json")
json.dump(declaration, open(p, "w"), indent=1)
print("frozen:", p)

# also write parent fasta
with open(os.path.join(run_dir, "01_preparation", "parent.fasta"), "w") as f:
    f.write(">huJ3_parent_121aa\n" + parent + "\n")
print("parent fasta written")
