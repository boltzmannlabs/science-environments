from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1
import json, glob
VH_REF="QVQLVQSGAEVKKPGSSVKVSCRASGDSFSRKYGISWVRQAPGQGFEWMGTIMPIVGLTTSAQKFQGRVTITADKSTSTAHMELNSLTSEDTAIYYCARDEIIGARPHWFDSWGQGTLVTVS"
VL_REF="EIVMTQSPAIMSVSPGKRATLSCRASQSVSSNLAWYQRKPGQAPRLLIYGSSTRATGIPARFSGSGSGTEFTLTISSLQSEDFAVYYCLQYYNWPRTFGQGTKVEI"
cands=json.load(open("/home/boltzmann10/.sci/cache/scratch/gal3bp_run/igdesign_run002_candidates.json"))["candidates"]
top={c["candidate"]:c for c in cands[:3]}
out={}
for C in ("G3I-01","G3I-02","G3I-03"):
    f=sorted(glob.glob(f"/home/boltzmann10/.sci/cache/scratch/gal3bp_run/run002_{C}/**/*_rank_001_*.pdb",recursive=True))
    assert len(f)==1, (C,f)
    p=f[0]
    s=PDBParser(QUIET=True).get_structure("x",p)
    seqs={}
    for ch in s[0]:
        seqs[ch.id]="".join(seq1(r.resname) for r in ch if r.id[0]==" ")
    # identify by length: 122=VH,106=VL,567=AG
    vh=[v for v in seqs.values() if len(v)==122][0]
    vl=[v for v in seqs.values() if len(v)==106][0]
    ag=[v for v in seqs.values() if len(v)==567][0]
    ok_vh = vh==top[C]["vh"]; ok_vl = vl==top[C]["vl"]
    # antigen check vs reference complex antigen
    s2=PDBParser(QUIET=True).get_structure("y","/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_results/inputs/gal3bp_w1_ref_complex/ref_rank1_clean.pdb")
    ag_ref=[ "".join(seq1(r.resname) for r in ch if r.id[0]==" ") for ch in s2[0] if ch.id=="C"][0]
    ok_ag = ag==ag_ref
    out[C]={"vh_match":ok_vh,"vl_match":ok_vl,"ag_match":ok_ag,"rank1_pdb":p}
    print(C, "VH:",ok_vh, "VL:",ok_vl, "AG:",ok_ag)
json.dump(out,open("/home/boltzmann10/.sci/cache/scratch/gal3bp_run/run002_seq_verification.json","w"),indent=1)
print("saved run002_seq_verification.json")
