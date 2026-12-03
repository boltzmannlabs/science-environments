# jsonl keys must be basename-without-.pdb = e.g. '2q8b'. Our keys were already basename with .pdb? Check
import json
e=json.loads(open('runs_w2/antibmpnn_inputs/fixed_positions.jsonl').readline())
print('key pdb field:', e['pdb'], '| top-level keys expected as pdb name without extension')
# ProteinMPNN jsonl format: {"pdb_name": [...]}? Actually fixed_positions_dict[b['name']][letter]; b['name'] = '2q8b'
# so JSONL lines must be {"2q8b": {"H": [...], "L": [...], "A": [...]}}
