import json
sel = json.load(open('results/task_013_c5_igdesign_cdr_redesign/selected_candidates.json'))
REF_VL = 'DIQMTQSPSSLSASVGDRVTITCGASENIYGALNWYQQKPGKAPKLLIYGATNLADGVPSRFSGSGSGTDFTLTISSLQPEDFATYYCQNVLNTPLTFGQGTKVEIK'
REF_VH = 'QVQLVQSGAEVKKPGASVKVSCKASGYIFSNYWIQWVRQAPGQGLEWMGEILPGSGSTEYTENFKDRVTMTRDTSTSTVYMELSSLRSEDTAVYYCARYFFGSSPNWYFDVWGQGTLVTVSS'
state = {"reference_native_Fv": {"doc_id": "6afb3c52dc1d60e5b460120e", "experiment_name": "Boltz-2 - 20261116-172432Z - b095d6", "seqs_hash": __import__('hashlib').sha256(json.dumps([REF_VH, REF_VL]).encode()).hexdigest()[:16]}}
for c in sel:
    state[c["candidate_id"]] = {"vh_prefix": c["vh"][:20], "vl_prefix": REF_VL[:20], "submitted": False}
json.dump(state, open('src/task_013_c5_igdesign_cdr_redesign/run_001_antibmpnn_matched/inputs/execution_records/boltz2_submission_state.json','w'), indent=1)
print("state file written; reference job accepted:", state["reference_native_Fv"]["doc_id"])
