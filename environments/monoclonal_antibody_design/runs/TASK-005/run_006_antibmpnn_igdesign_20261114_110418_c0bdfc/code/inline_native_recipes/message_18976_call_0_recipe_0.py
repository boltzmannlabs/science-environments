import json, csv, glob
SRC="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_results"
RSLT="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_results"
designs=json.load(open(f"{SRC}/gal3bp_w2_cdr_design/outputs/candidate_designs.json"))
chem={c: json.load(open(f"{SRC}/gal3bp_w3_candidate_eval/outputs/interface_chem_{c}.json")) for c in ("G3BPD-14","G3BPD-04","G3BPD-17")}
agre=json.load(open(f"{SRC}/gal3bp_w3_candidate_eval/outputs/candidate_model_agreement.json"))
# iptm tables from extracted score jsons
iptm={}
for C in ("G3BPD-14","G3BPD-04","G3BPD-17"):
    per={}
    for f in glob.glob(f"{SRC}/gal3bp_w3_candidate_eval/outputs_{C}/extracted/**/*scores_rank_0*.json", recursive=True):
        d=json.load(open(f)); per[f.split('scores_rank_')[1][:3]]=d.get("iptm",0)
    iptm[C]=per
germ=json.load(open(f"{SRC}/gal3bp_w3_candidate_eval/outputs/anarci_candidates_summary.json"))
# candidates.csv
with open(f"{RSLT}/candidates.csv","w",newline="") as f:
    w=csv.writer(f)
    w.writerow(["candidate_id","source","antibmpnn_score","seq_recovery","n_vh_mut","n_vl_mut","vh","vl"])
    for d in designs:
        w.writerow([d["candidate"],"AntiBMPNN CDR redesign of BDBV-43 (PDB 7KEW Fv) on AFM ref complex rank_001",
                    d["score"],d["seq_recovery"],len(d["vh_mutations"]),len(d["vl_mutations"]),d["vh"],d["vl"]])
# shortlist.csv
with open(f"{RSLT}/shortlist.csv","w",newline="") as f:
    w=csv.writer(f)
    w.writerow(["candidate_id","selection_rank","basis"])
    for i,(C,why) in enumerate([("G3BPD-14","best AntiBMPNN score 0.3360; matched AFM iptm 0.68 (ref 0.32)"),
                                ("G3BPD-04","AntiBMPNN score 0.3361; matched AFM iptm 0.66"),
                                ("G3BPD-17","AntiBMPNN score 0.3459; matched AFM iptm 0.56")],1):
        w.writerow([C,i,why])
# sequences.fasta
with open(f"{RSLT}/sequences.fasta","w") as f:
    f.write(">BDBV43_VH_reference\nQVQLVQSGAEVKKPGSSVKVSCRASGDSFSRKYGISWVRQAPGQGFEWMGTIMPIVGLTTSAQKFQGRVTITADKSTSTAHMELNSLTSEDTAIYYCARDEIIGARPHWFDSWGQGTLVTVS\n")
    f.write(">BDBV43_VL_reference\nEIVMTQSPAIMSVSPGKRATLSCRASQSVSSNLAWYQRKPGQAPRLLIYGSSTRATGIPARFSGSGSGTEFTLTISSLQSEDFAVYYCLQYYNWPRTFGQGTKVEI\n")
    for C in ("G3BPD-14","G3BPD-04","G3BPD-17"):
        d=next(x for x in designs if x["candidate"]==C)
        f.write(f">{C}_VH\n{d['vh']}\n>{C}_VL\n{d['vl']}\n")
# metrics.csv
with open(f"{RSLT}/metrics.csv","w",newline="") as f:
    w=csv.writer(f)
    w.writerow(["candidate_id","eval","iptm_rank1","iptm_all_ranks","n_iface_residue_pairs","n_heavy_contacts_5A","n_hbonds","hbond_share_pct","n_salt_bridges","n_CC_contacts","prodigy_contacts","prodigy_dG_kcal_mol","prodigy_Kd_M_25C","paratope_res","epitope_res","top2_epitope_jaccard","germline_VH","germline_VL"])
    ref_chem=json.load(open(f"{SRC}/gal3bp_w1_ref_complex/outputs/interface_chem_ref.json"))
    w.writerow(["BDBV43_reference","AFM rank_001 (doc 6af879cf)",0.32,"0.32;0.27;0.27;0.27;0.26",
                ref_chem["n_interface_residue_pairs_CA_independent"],ref_chem["n_heavy_atom_contacts_5A"],ref_chem["n_hbonds"],
                ref_chem["hbond_share_of_contacts_pct"],ref_chem["n_salt_bridges"],ref_chem["n_carbon_carbon_contacts_5A"],
                72,-9.2,"1.7e-07",len(ref_chem["paratope_residues"]),len(ref_chem["epitope_residues"]),0.0,
                "IGHV1-69*02/IGHJ5*01","IGKV3-15*01/IGKJ1*01"])
    prod={"G3BPD-14":(63,-8.7,"4.5e-07"),"G3BPD-04":(63,-8.7,"4.1e-07"),"G3BPD-17":(63,-8.6,"5.2e-07")}
    for C in ("G3BPD-14","G3BPD-04","G3BPD-17"):
        c=chem[C]
        w.writerow([C,"AFM rank_001 (matched)",round(iptm[C]["001"],2),
                    ";".join(str(round(iptm[C][k],2)) for k in sorted(iptm[C])),
                    c["n_interface_residue_pairs_CA_independent"],c["n_heavy_atom_contacts_5A"],c["n_hbonds"],
                    c["hbond_share_of_contacts_pct"],c["n_salt_bridges"],c["n_carbon_carbon_contacts_5A"],
                    prod[C][0],prod[C][1],prod[C][2],len(c["paratope_residues"]),len(c["epitope_residues"]),
                    agre.get(C,{}).get("jaccard_epitope","n/a"),
                    germ[f"{C}_VH"]["germline"]["v"]+"/"+germ[f"{C}_VH"]["germline"]["j"],
                    germ[f"{C}_VL"]["germline"]["v"]+"/"+germ[f"{C}_VL"]["germline"]["j"]])
# benchmark_comparison.csv
with open(f"{RSLT}/benchmark_comparison.csv","w",newline="") as f:
    w=csv.writer(f)
    w.writerow(["metric","study_reported_value","this_work_value","candidate","verdict","notes"])
    w.writerow(["interface interactions (ref complex)","161 (ref) / 165 (candidate)","26 residue pairs; 1387 atom contacts (ref)","BDBV43_reference","not_comparable","study full text unobtainable (NEEDS_INPUT); definitions of 'interaction' unknown; our values from AFM model"])
    w.writerow(["H-bond share of interactions","~67%","4.7% (9/193 donor-acceptor class) / 9 H-bonds total","BDBV43_reference","not_comparable","same NEEDS_INPUT caveat; different contact definition"])
    w.writerow(["interface RMSD selection boundary","5 A (heated MD replicas, 3 replicas)","18-28 A across 5 independent AFM models; 0/130 pairs persist in >=3 models","BDBV43_reference","not_comparable","predictor sampling is not heated-MD replica sampling; protocol incomparable"])
    w.writerow(["E1 glycan dSASA","2.9 A2 (study definition)","245.3 A2 occlusion at N344 (simplified model, BACK-domain window)","BDBV43_reference","not_comparable","E1 epitope residue list NEEDS_INPUT; simplified glycan model per skill script conventions"])
    w.writerow(["engine confidence, ref vs redesigned","not reported in abstract","iptm 0.32 ref -> 0.68/0.66/0.56 (G3BPD-14/04/17)","G3BPD-14","computational_only","confidence is not affinity; redesigned CDRs predicted more confident interfaces"])
    w.writerow(["binding affinity (Prodigy)","not reported in obtainable text","-9.2 ref; -8.6 to -8.7 candidates (kcal/mol)","G3BPD-14","computational_only","Prodigy ICC predicted values, not measurements"])
print("wrote candidates.csv, shortlist.csv, sequences.fasta, metrics.csv, benchmark_comparison.csv")
import subprocess; print(subprocess.run(["ls","-la",RSLT],capture_output=True,text=True).stdout)