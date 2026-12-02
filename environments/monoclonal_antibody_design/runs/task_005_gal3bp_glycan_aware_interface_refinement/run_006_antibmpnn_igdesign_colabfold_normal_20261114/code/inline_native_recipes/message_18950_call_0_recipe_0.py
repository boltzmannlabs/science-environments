import json, glob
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
verify={}
for C,f in (("G3BPD-14","G3BPD-14_rank1.pdb"),("G3BPD-04","G3BPD-04_rank1.pdb"),("G3BPD-17","G3BPD-17_rank1.pdb")):
    vh=seq_from_pdb(f"{S}/{f}","A"); vl=seq_from_pdb(f"{S}/{f}","B")
    ok_vh = vh==cand[C]["vh"]; ok_vl = vl==cand[C]["vl"]
    verify[C]={"vh_match":ok_vh,"vl_match":ok_vl,"len_vh":len(vh),"len_vl":len(vl)}
    print(C, "VH match:", ok_vh, "| VL match:", ok_vl)
json.dump(verify, open(f"{S}/candidate_sequence_verification.json","w"), indent=2)