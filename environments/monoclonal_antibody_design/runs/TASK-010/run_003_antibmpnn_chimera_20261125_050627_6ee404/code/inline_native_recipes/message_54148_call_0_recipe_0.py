from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
OUT=f"{ROOT}/runs_w2/boltz2_predictions"
r = terminal(f"""
# Build a single-sequence (empty MSA) YAML for the 2q8b pilot, scientifically
# appropriate for a designed CDR-H3 (no meaningful homolog MSA) and avoids server.
/home/boltzmann10/anaconda3/envs/struct-filter/bin/python - <<'PY'
import os
OUT="{OUT}"
CID="2q8b_H_L_A"
seqs={{}}
name=None
for ln in open(os.path.join(OUT,CID+'.fasta')):
    ln=ln.strip()
    if ln.startswith('>'): name=ln[1:].split('|')[0]
    elif ln: seqs[name]=ln
lines=["sequences:"]
for i,(k,v) in enumerate(seqs.items()):
    lines+= [f"  - protein:", f"      id: {chr(65+i)}", f"      sequence: \"{v}\"", f"      msa: empty"]
lines+=["version: 1"]
open(os.path.join(OUT,CID+'.empty.yaml'),'w').write('\\n'.join(lines)+'\\n')
print('yaml written, chains:', list(seqs))
PY
echo '=== head of yaml ==='; head -8 {OUT}/2q8b_H_L_A.empty.yaml
""", timeout=30)
print(r["output"][:2000])
