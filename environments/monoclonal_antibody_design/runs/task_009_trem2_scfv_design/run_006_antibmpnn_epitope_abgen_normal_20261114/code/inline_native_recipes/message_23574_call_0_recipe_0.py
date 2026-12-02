import json
# The saved literal submission payloads for run_001's four evaluations:
d = json.load(open("/home/boltzmann10/.sci/cache/scratch/task009_boltz2_payloads.json"))
print(type(d), len(d) if hasattr(d, '__len__') else '')
s = json.dumps(d)
print(s[:400])
print("...")
# Intended FASTA:
fa = open("/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_001_antibmpnn_matched/trem2_results/designed_sequences.fasta").read()
print("fasta headers:", [l for l in fa.splitlines() if l.startswith(">")][:8])
