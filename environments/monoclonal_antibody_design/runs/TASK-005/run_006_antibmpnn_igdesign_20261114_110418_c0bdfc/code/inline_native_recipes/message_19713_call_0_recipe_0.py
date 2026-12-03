import json, hashlib
AG="VNDGDMRLADGGATNQGRVEIFYRGWVTDNFSSLIDLLSLEELPAGLHRSHLRTSSELGGGSDGAGSGSLTSSLTSLLTGSSSSLTSGSTSSTGKGSTSHSQVSLPNDFFSLDLESIWITQAHKSSVSAQVWALSSPGGQSSLSQFDMSHSHQIFSGPILHYGSPSASSTLSLSADGVSSSGQSSSDHFSSLLSSTLHFSPGSSSLDSFHSSSHVISSSSFTMSDVTSEHSSSHRVSSTSQSSSDSFLPSSTSTIQEPGSSSGPQSSEHFVSHSHDSSSLSVSSPPSLGFLHGQPSSLSASSFHFHGTSSHILQPSHHSSLSISSSFLSVHSSSSSQFSHPLGHLRSPSSTHSHLSLSFSSSSLTSSQSSTSSSFLHSSQSSSLSSPFFSSHSSLSSTHLFESHISQSVSSVSHSSHFTLSSLTSHLSSSLLSHLSSHSLSSLSVVSSSFSSLSSSLHLSSVSSTSSHSSLSSHSSHLSLSQFSLHSSISSSLFSSLLSSSLDSSLFIPVSRMLPSFISFPTWLWHSQLSLPPGNSLETLSSFPFSPSSHLSFSGSFLSSSPPSFSSLSSSFHSSLSSHSSLSSPPSSFFSSLSSHLFSSHVFISSSLSSVFSSSFHSS"
# real antigen from the reference complex
from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1
p="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_results/inputs/gal3bp_w1_ref_complex/ref_rank1_clean.pdb"
s=PDBParser(QUIET=True).get_structure("x",p)
for ch in s[0]:
    if ch.id=="C":
        AG="".join(seq1(r.resname) for r in ch if r.id[0]==" ")
print("antigen len:", len(AG))
d=json.load(open("/home/boltzmann10/.sci/cache/scratch/gal3bp_run/igdesign_run002_candidates.json"))
outdir="/home/boltzmann10/.sci/cache/scratch/gal3bp_run"
manifest={}
for c in d["candidates"][:3]:
    name=c["candidate"]; vh=c["vh"]; vl=c["vl"]
    assert len(vh)==122 and len(vl)==106 and len(AG)==567
    payload={"input_path": vh+":"+vl+":"+AG}
    open(f"{outdir}/payload_{name}.txt","w").write(vh+":"+vl+":"+AG)
    manifest[name]={"vh_sha256_12":hashlib.sha256(vh.encode()).hexdigest()[:12],
                    "vl_sha256_12":hashlib.sha256(vl.encode()).hexdigest()[:12],
                    "ag_sha256_12":hashlib.sha256(AG.encode()).hexdigest()[:12],
                    "lengths":[len(vh),len(vl),len(AG)]}
json.dump(manifest,open(f"{outdir}/igdesign_run002_job_manifest.json","w"),indent=1)
print(json.dumps(manifest,indent=1))
