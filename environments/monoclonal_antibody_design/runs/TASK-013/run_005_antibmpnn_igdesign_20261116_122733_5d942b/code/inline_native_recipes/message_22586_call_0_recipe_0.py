import json, hashlib
sel = json.load(open('results/task_013_c5_igdesign_cdr_redesign/selected_candidates.json'))
REF_VL = 'DIQMTQSPSSLSASVGDRVTITCGASENIYGALNWYQQKPGKAPKLLIYGATNLADGVPSRFSGSGSGTDFTLTISSLQPEDFATYYCQNVLNTPLTFGQGTKVEIK'
REF_VH = 'QVQLVQSGAEVKKPGASVKVSCKASGYIFSNYWIQWVRQAPGQGLEWMGEILPGSGSTEYTENFKDRVTMTRDTSTSTVYMELSSLRSEDTAVYYCARYFFGSSPNWYFDVWGQGTLVTVSS'
reg = {
 "reference_native_Fv": {"doc_id": "6afb3c52dc1d60e5b460120e", "experiment_name": "Boltz-2 - 20261116-172432Z - b095d6", "vh_sha256_16": hashlib.sha256(REF_VH.encode()).hexdigest()[:16]},
 "ab_hcdr123_s065": {"doc_id": "6afb3c747426d09ad749d3c8", "experiment_name": "Boltz-2 - 20261116-172507Z - 6576f4", "vh_sha256_16": hashlib.sha256(sel[0]["vh"].encode()).hexdigest()[:16]},
 "ab_hcdr3only_s045": {"doc_id": "6afb3c9775ff2e0d02e6ec64", "experiment_name": "Boltz-2 - 20261116-172541Z - 07dfe6", "vh_sha256_16": hashlib.sha256(sel[1]["vh"].encode()).hexdigest()[:16]},
 "ig_hcdr123_s069": {"doc_id": "6afb3ca5c3dde753301b1a9e", "experiment_name": "Boltz-2 - 20261116-172556Z - 43bafa", "vh_sha256_16": hashlib.sha256(sel[2]["vh"].encode()).hexdigest()[:16]},
 "ig_hcdr123_s063": {"doc_id": "6afb3cb4ef7b50fcff15bec7", "experiment_name": "Boltz-2 - 20261116-172611Z - a65161", "vh_sha256_16": hashlib.sha256(sel[3]["vh"].encode()).hexdigest()[:16]},
 "ig_hcdr3_s002": {"doc_id": "6afb3cc27fc9c7f56da828d2", "experiment_name": "Boltz-2 - 20261116-172625Z - d84538", "vh_sha256_16": hashlib.sha256(sel[4]["vh"].encode()).hexdigest()[:16]},
 "ig_hcdr3_s031": {"doc_id": "6afb3cd1ef7b50fcff15bed4", "experiment_name": "Boltz-2 - 20261116-172640Z - 6194cd", "vh_sha256_16": hashlib.sha256(sel[5]["vh"].encode()).hexdigest()[:16]},
}
p = 'src/task_013_c5_igdesign_cdr_redesign/run_001_antibmpnn_matched/inputs/execution_records/boltz2_job_registry.json'
json.dump(reg, open(p,'w'), indent=1)
# verify registry covers exactly reference + 6 selected and doc ids unique
assert set(reg) == {"reference_native_Fv"} | {c["candidate_id"] for c in sel}
assert len({v["doc_id"] for v in reg.values()}) == 7
print("registry verified: 7 unique doc_ids")
