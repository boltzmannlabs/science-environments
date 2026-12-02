from sci_tools import terminal
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
# write reference sequences programmatically from the PDB helper output
print(terminal(f"""/home/boltzmann10/anaconda3/bin/python - <<'PY'
import subprocess, json
p="{RUN}/inputs/5i5k_HLB.pdb"
out=subprocess.check_output(["/home/boltzmann10/anaconda3/bin/python","/home/boltzmann10/.sci/skills/fixed-framework-cdr-design/scripts/extract_antibody_vhvl_from_pdb.py",p],text=True)
seqs={}
cur=None
for line in out.splitlines():
    if line.startswith("Chain "):
        cur=line.split(":")[0].split()[1]; seqs[cur]=""
    elif cur and line.strip() and all(c in "ACDEFGHIKLMNPQRSTVWY" for c in line.strip()):
        seqs[cur]+=line.strip()
vh=seqs["H"][:122]; vl=seqs["L"][:107]
print("VH len",len(vh),"VL len",len(vl))
print("VH",vh); print("VL",vl)
assert vh[25:33]=="GYIFSNYW" and vh[50:58]=="ILPGSGST" and vh[96:111]=="ARYFFGSSPNWYFDV"
json.dump({{"vh":vh,"vl":vl}}, open("{RUN}/analysis/reference_domains.json","w"), indent=2)
PY""")["output"])
