import json
cand={c["candidate"]:c for c in json.load(open("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_w2_cdr_design/outputs/extracted/candidate_designs.json"))}
payloads={
 "doc1_6af89c88445ae94313c3cd2a":"QVQLVQSGAEVKKPGSSVKVSCRASGGTFSSSYAISWVRQAPGQGFEWMGTIMPIFGVTNYAQKFQGRVTITADKSTSTAHMELNSLTSEDTAIYYCARDEIIGGAPYPFDYWGQGTLVTVS:EIVMTQSPAIMSVSPGKRATLSCRASQSVSNYLAWYQQKPGQAPRLLIYGSSTRATGVPARFSGSGSGTEFTLTISSLQSEDFAVYYCLQYYNWPRTFGQGTKVEI",
 "doc2_6af89c8f9de6b44b075d8b57":"QVQLVQSGAEVKKPGSSVKVSCRASGGTFSFSYAISWVRQAPGQGFEWMGTIMPIFGVTNYAQKFQGRVTITADKSTSTAHMELNSLTSEDTAIYYCARDEIIGGAPYPFDYWGQGTLVTVS:EIVMTQSPAIMSVSPGKRATLSCRASQSVSSNLAWYQQKPGQAPRLLIYGSSTRATGVPARFSGSGSGTEFTLTISSLQSEDFAVYYCLQYYNWPRTFGQGTKVEI",
 "doc4_6af89cb19de6b44b075d8b69":open("payload_G3BPD-17.txt").read().strip().rsplit(":",1)[0],
}
for doc,p in payloads.items():
    vh,vl=p.split(":")
    match=[name for name,c in cand.items() if c["vh"]==vh and c["vl"]==vl]
    print(doc, "->", match if match else "NO MATCH (VL? checking VH only...)")
    if not match:
        vm=[name for name,c in cand.items() if c["vh"]==vh]
        print("   VH-only match:", vm)
