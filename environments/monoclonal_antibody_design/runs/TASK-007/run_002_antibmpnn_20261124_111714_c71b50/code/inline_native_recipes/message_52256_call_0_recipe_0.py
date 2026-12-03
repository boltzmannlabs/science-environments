import json, os

# P3: build fixed-position jsonl masks for both generators on the frozen parent (chain A, one-based 1-121)
prep = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/01_preparation"

cdr1_mask = list(range(26, 34))            # 26-33 designable
cdr3_mask = [97, 101, 103, 104, 105, 106]  # designable
all_pos = list(range(1, 122))

# fixed = everything except designable (i.e., specify_non_fixed semantics: we pass designable via fixed_positions as design positions? No—)
# ProteinMPNN: fixed_positions_jsonl lists FIXED positions; designable = complement.
g1_fixed = [p for p in all_pos if p not in cdr1_mask]
g2g3_fixed = [p for p in all_pos if p not in cdr3_mask]

# chain_id_jsonl: chain A designable
for name, mask, fixed in [("g1_cdr1", cdr1_mask, g1_fixed), ("g23_cdr3", cdr3_mask, g2g3_fixed)]:
    with open(f"{prep}/{name}_chain_id.jsonl", "w") as f:
        f.write(json.dumps({"A": "design"}) + "\n")
    with open(f"{prep}/{name}_fixed_positions.jsonl", "w") as f:
        f.write(json.dumps({"A": [str(p) for p in fixed]}) + "\n")

# residue map documentation
resmap = {
    "numbering": "one-based 1-121 on the supplied parent sequence; frozen model chain A residues are numbered 1-121 in order",
    "parent_sequence_sha256": "ce830e00d9e6a76c1cffa87f4b1665ee8e654672d23029f604edc132044b5797",
    "segments": {
        "CDR1_full_26_33": "GSIFNQYA (all 8 designable in G1)",
        "CDR3_full_94_110": "ARSKSTYISYNSNGYDY",
        "CDR3_mask": "97=K, 101=I, 103=Y, 104=N, 105=S, 106=N (designable in G2/G3)",
        "CDR3_protected_98_100": "98=S, 99=T, 100=Y (always fixed)"
    },
    "mask_files": {
        "g1": ["01_preparation/g1_cdr1_chain_id.jsonl", "01_preparation/g1_cdr1_fixed_positions.jsonl"],
        "g2_g3": ["01_preparation/g23_cdr3_chain_id.jsonl", "01_preparation/g23_cdr3_fixed_positions.jsonl"]
    },
    "frozen_model_sha256": "bab44d652eaab7ba4faf1a5b5ec7daef5e324ace065a321e80f89745088063b1"
}
json.dump(resmap, open(f"{prep}/residue_map.json", "w"), indent=1)
print("mask jsonl + residue map written")
for f in sorted(os.listdir(prep)):
    print(" ", f)
