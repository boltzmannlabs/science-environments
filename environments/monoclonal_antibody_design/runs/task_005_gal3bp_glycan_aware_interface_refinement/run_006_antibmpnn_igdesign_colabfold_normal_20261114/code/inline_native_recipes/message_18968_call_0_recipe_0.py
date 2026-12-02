three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
import json
B="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_005_gal3bp_glycan_aware_interface_refinement"
cand={c["candidate"]:c for c in json.load(open(f"{B}/gal3bp_w2_cdr_design/outputs/candidate_designs.json"))}
def seq(p, ch):
    res={}
    for l in open(p):
        if l.startswith("ATOM") and l[21]==ch and l[12:16].strip()=="CA": res[int(l[22:26])]=l[17:20].strip()
    return "".join(three2one.get(res[k],"X") for k in sorted(res))
vh=seq("G3BPD-17_rank1.pdb","A"); vl=seq("G3BPD-17_rank1.pdb","B")
print("VH match:", vh==cand["G3BPD-17"]["vh"], "| VL match:", vl==cand["G3BPD-17"]["vl"])
assert vh==cand["G3BPD-17"]["vh"] and vl==cand["G3BPD-17"]["vl"], "SEQUENCE MISMATCH"
