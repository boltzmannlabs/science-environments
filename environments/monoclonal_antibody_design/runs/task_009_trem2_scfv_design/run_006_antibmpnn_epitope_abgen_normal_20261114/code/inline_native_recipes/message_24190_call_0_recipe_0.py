import hashlib, json
from pathlib import Path
proof = json.load(open("/home/boltzmann10/.sci/cache/scratch/codex_chat_monitor_20261116/task9_original_reference_binding_proof.json"))
print("root proof keys:", json.dumps(proof, indent=1)[:900])
AA={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
seqs={}; seen=set()
for ln in open("/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_002_epitope_abgen/inputs/trem2_antibody_HL.pdb"):
    if ln.startswith("ATOM") and ln[12:16].strip()=="CA":
        k=(ln[21],int(ln[22:26]))
        if k in seen: continue
        seen.add(k); seqs.setdefault(ln[21],[]).append(AA[ln[17:20].strip()])
H123="".join(seqs["H"]); L107="".join(seqs["L"]); scfv=H123+"GGGGSGGGGSGGGGS"+L107
print("my H123 sha1:", hashlib.sha1(H123.encode()).hexdigest())
print("my L107 sha1:", hashlib.sha1(L107.encode()).hexdigest())
print("my scfv245 sha1:", hashlib.sha1(scfv.encode()).hexdigest())
print("VL tail 18:", L107[-18:])
