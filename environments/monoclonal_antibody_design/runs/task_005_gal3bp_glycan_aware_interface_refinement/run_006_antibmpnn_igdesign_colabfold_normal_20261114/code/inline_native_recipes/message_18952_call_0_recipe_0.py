import json
three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
S="/home/boltzmann10/.sci/cache/scratch/gal3bp_run"
B="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_005_gal3bp_glycan_aware_interface_refinement"
cand={c["candidate"]:c for c in json.load(open(f"{B}/gal3bp_w2_cdr_design/outputs/candidate_designs.json"))}
def seq_from_pdb(p, chain):
    res={}
    for l in open(p):
        if l.startswith("ATOM") and l[21]==chain and l[12:16].strip()=="CA":
            res[int(l[22:26])]=l[17:20].strip()
    return "".join(three2one.get(res[k],"X") for k in sorted(res))
vl=seq_from_pdb(f"{S}/G3BPD-17_rank1.pdb","B")
wt=cand["G3BPD-17"]["vl"]
print("model VL:", vl)
print("design VL:", wt)
print("diffs:", [(i+1,a,b) for i,(a,b) in enumerate(zip(wt,vl)) if a!=b])