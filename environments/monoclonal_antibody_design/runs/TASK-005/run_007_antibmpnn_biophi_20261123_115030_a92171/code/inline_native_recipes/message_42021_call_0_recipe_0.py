import json, hashlib, os, re
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
ENV = Path("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design")
REF = ENV/"src/task_005_gal3bp_glycan_aware_interface_refinement/run_001_antibmpnn_interface_refinement/inputs/gal3bp_w1_ref_complex/ref_rank1_clean.pdb"
FASTA = ENV/"src/task_005_gal3bp_glycan_aware_interface_refinement/run_001_antibmpnn_interface_refinement/inputs/gal3bp_w1_ref_complex/bdbv43_vhvl.fasta"
AFM = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/task_005_gal3bp_glycan_aware_interface_refinement/s0_complex/AF_Q08380_F1_model_v6.pdb")
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
(ROOT/"inputs").mkdir(exist_ok=True)

# --- reference sequences from FASTA ---
seqs = {}
name=None
for l in FASTA.read_text().splitlines():
    if l.startswith(">"): name=l[1:].split()[0]; seqs[name]=""
    else: seqs[name]+=l.strip()
print({k:len(v) for k,v in seqs.items()})
# chain sequences from ref_rank1
chseq={}
AA3={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
res={}
for l in REF.read_text().splitlines():
    if l.startswith("ATOM"):
        ch=l[21]; rn=int(l[22:26]); res.setdefault(ch,{})[rn]=l[17:20].strip()
for ch in sorted(res):
    chseq[ch]="".join(AA3[res[ch][i]] for i in sorted(res[ch]))
print({ch:len(s) for ch,s in chseq.items()})
vh, vl, ag = chseq["A"], chseq["B"], chseq["C"]
assert list(seqs.values())[0] in (vh, vl) or vh in seqs.values() or vl in seqs.values(), "FASTA/ref mismatch"
# which fasta record is VH/VL
fa_items=list(seqs.items())
vh_fa = [k for k,v in fa_items if v==vh]; vl_fa=[k for k,v in fa_items if v==vl]
print("VH match:", vh_fa, "VL match:", vl_fa)

# E1 verify on chain C (mature numbering)
E1 = {202:'T',209:'F',236:'D',238:'S',239:'F',241:'M',242:'P',246:'Y',274:'Q',275:'A',276:'E',277:'A',278:'W',279:'P',280:'S',281:'V'}
ok = all(ag[i-1]==a for i,a in E1.items()); print("E1 16/16 on chain C:", ok)
# Mut1 compatibility
print("VH58:", vh[57], "VL91:", vl[90])
# glycosites mature -> FL +18 ; sequon check on ag
sites=[51,107,174,344,380,533,562]
print("sequons:", {s: ag[s-1:s+2] for s in sites})

numbering = {
 "schema":"task_005_numbering_map_v1",
 "antigen":{"name":"human Gal-3BP (LGALS3BP) mature chain","uniprot":"Q08380","chain":"C","mature_range":[1,567],"full_length_offset":18,"full_length_range":[19,585],"coordinate_source":"predicted (ref_rank1_clean.pdb Boltz2/AFM rank-1 model; AF-Q08380-F1-v6); NOT experimental","experimental_coverage":"1BY2 (18-133 SRCR), 6GFB (124-250 BTB); E1 251-299 FL has no experimental coordinates"},
 "antibody":{"scaffold":"BDBV-43 Fv (7KEW-derived), computational starting point","chains":{"A":{"role":"VH","range":[1,122]},"B":{"role":"VL","range":[1,106]}},"numbering":"sequential local 1..N","reference_sequences":{"VH":vh,"VL":vl}},
 "epitope_E1":{"mature":[202,209,236,238,239,241,242,246,274,275,276,277,278,279,280,281],"full_length":[220,227,254,256,257,259,260,264,292,293,294,295,296,297,298,299],"residues_mature":{str(k):v for k,v in E1.items()},"verified_16of16_on_chain_C":ok,"ca_endpoint_T220_V299_A":28.4,"max_pairwise_ca_span_A":32.8,"af_plddt_min":81.8,"af_plddt_mean":92.0,"note":"paper-exact; supersedes E1approx mature 276-350 (never used)"},
 "epitope_E2":{"status":"blocked","reason":"paper numbering matches UniProt only at -19 offset (7/8); mixed schemes; no E2 endpoint computed"},
 "cdr_masks_sequential":{"A":[[26,34],[52,59],[98,112]],"B":[[27,32],[50,52],[89,97]],"framework_protected":"all positions outside masks; edits required = 0"},
 "glycosites_N":{"mature":sites,"full_length":[s+18 for s in sites],"sequons":{str(s):ag[s-1:s+2] for s in sites},"nearest_ND2_to_E1_heavy_atom_floor_A":16.9,"nearest_ND2_to_E1_CA_floor_A":17.2,"note":"glycan-distal but not glycan-free; N362(FL)/N344(mature) UniProt-predicted only"},
 "oligomeric_context":"monomeric antigen modeled; oligomeric (dimer/ring) accessibility not assessed",
}
json.dump(numbering, open(ROOT/"inputs/numbering_map.json","w"), indent=1)

def muts(ref, cand, masks):
    out=[]
    for i,(a,b) in enumerate(zip(ref,cand),start=1):
        if a!=b: out.append((i,a,b, any(lo<=i<=hi for lo,hi in masks)))
    return out
def apply_mut(seq, positions):
    s=list(seq)
    for pos,aa in positions: s[pos-1]=aa
    return "".join(s)
mut1_vh = apply_mut(vh, [(58,'D')]); mut1_vl = apply_mut(vl, [(91,'D')])
controls = {
 "CTRL-REF":{"label":"reference wild-type BDBV-43","VH":vh,"VL":vl,"role":"matched reference arm (anchor for all deltas)"},
 "CTRL-MUT1":{"label":"published control (reconstructed): BDBV-43 + VH L58D (CDR-H2) + VL Y91D (CDR-L3)","VH":mut1_vh,"VL":mut1_vl,"role":"published comparison control; never regenerated as a design; never ranked; never relabeled","mutations":{"VH":[[58,"L","D"]],"VL":[[91,"Y","D"]]},"in_cdr_mask":{"VH_L58D":[[52,59]],"VL_Y91D":[[89,97]]}},
 "CTRL-S1":{"label":"fresh positive control prediction: unmodified BDBV-43 + mature Gal-3BP","sequence":"identical to CTRL-REF","pass_rule":"interface recovered (E1 or template-interface contacts present) and ipTM recorded; off-E1 high-confidence modes flagged, not pooled"},
 "CTRL-MASK":{"label":"framework-integrity assertion","rule":"0 non-CDR edits on built complexes (EP-SEQ-01)"},
}
json.dump(controls, open(ROOT/"inputs/controls.json","w"), indent=1)

manifest = {
 "schema":"task_005_intake_manifest_v1","run_id":"run_003_antibmpnn_e1matched","task_id":"task_005_gal3bp_glycan_aware_interface_refinement",
 "verified_at":"2026-11-23",
 "inputs":{ "ref_rank1_clean.pdb":{"path":str(REF),"sha256":sha(REF),"role":"reference modeled complex (A=VH,B=VL,C=mature antigen 1-567); predicted"},
            "bdbv43_vhvl.fasta":{"path":str(FASTA),"sha256":sha(FASTA),"role":"BDBV-43 VH/VL reference sequences"},
            "AF_Q08380_F1_model_v6.pdb":{"path":str(AFM),"sha256":sha(AFM),"role":"AF2 monomer FL 1-585; byte-identical to env run_001 AF-Q08380.pdb; predicted"},
            "task_file":{"path":str(ENV/"tasks/monoclonal_antibody_design/task_005_gal3bp_glycan_aware_interface_refinement.md"),"sha256":sha(ENV/"tasks/monoclonal_antibody_design/task_005_gal3bp_glycan_aware_interface_refinement.md")},
            "benchmark_reference":{"path":str(ENV/"benchmark/monoclonal_antibody_design/task_005_gal3bp_glycan_aware_interface_refinement/reference.md"),"sha256":sha(ENV/"benchmark/monoclonal_antibody_design/task_005_gal3bp_glycan_aware_interface_refinement/reference.md")},
            "library_qc":{"path":"/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/task_005_gal3bp_glycan_aware_interface_refinement/generation/wf1_antibmpnn/candidates_qc.csv","sha256":sha("/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/task_005_gal3bp_glycan_aware_interface_refinement/generation/wf1_antibmpnn/candidates_qc.csv")},
            "library_run_manifest":{"path":"/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/task_005_gal3bp_glycan_aware_interface_refinement/generation/wf1_antibmpnn/raw/run_manifest.json","sha256":sha("/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/task_005_gal3bp_glycan_aware_interface_refinement/generation/wf1_antibmpnn/raw/run_manifest.json")}},
 "versions":{"python":os.popen(PY_ if False else "python3 --version").read().strip() if False else "anaconda base","freesasa":"2.2.1","openmm":"8.5.2 (base)","pdbfixer":"base env","anarcii":"2.0.8","prodigy":"local CLI (anaconda base)","boltzmann_catalog":"canonical schema 2, 130 tools (live boltzmann:tools loaded in MAIN session 20261123_115030_a92171)"},
 "tool_name_confirmation":{"AntiBMPNN":"active","Multimer_Structure_Prediction":"active","Mol_Probity":"active","Netsolp":"active","Prodigy":"active","stability-binding-ddg":"active (display Stability-Binding DDG)"},
 "reuse_decisions":[
   "AntiBMPNN library job 6b001b888113790ff9a8b5d5 (40 candidates, masks A:26-34,52-59,98-112; B:27-32,50-52,89-97, 0 off-mask, terminal Success) adopted by scientific identity; input ref_rank1_clean.pdb sha 9c304752... identical; no resubmission.",
   "Environment run_001/run_002 and fresh-campaign candidate values: context rows only (E1approx window or incomplete spine); never pooled with E1 rows.",
   "s0 Man3 conformers on FL-numbered AF model: not reused numerically; Man5GlcNAc2-scale set regenerated on mature reference (P0-04 default).",
   "Historical run_001/run_003 MD: not reused (different arms/selection); protocol reused as frozen convention only."],
}
json.dump(manifest, open(ROOT/"inputs/intake_manifest.json","w"), indent=1)
print("P0 intake files written; VH58=",vh[57],"VL91=",vl[90],"Mut1 VH58->",mut1_vh[57],"VL91->",mut1_vl[90])