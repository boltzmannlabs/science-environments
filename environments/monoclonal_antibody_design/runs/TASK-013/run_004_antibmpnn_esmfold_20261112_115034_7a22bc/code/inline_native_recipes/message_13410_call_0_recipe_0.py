import csv, json

base = '/home/boltzmann10/.sci/workspace/outputs'
REF_VH = "QVQLVQSGAEVKKPGASVKVSCKASGYIFSNYWIQWVRQAPGQGLEWMGEILPGSGSTEYTENFKDRVTMTRDTSTSTVYMELSSLRSEDTAVYYCARYFFGSSPNWYFDVWGQGTLVTVSS"
REF_VL = "DIQMTQSPSSLSASVGDRVTITCGASENIYGALNWYQQKPGKAPKLLIYGATNLADGVPSRFSGSGSGTDFTLTISSLQPEDFATYYCQNVLNTPLTFGQGTKVEIK"

# Job 2 manifest
m2 = json.load(open(f'{base}/_hcd123/run_manifest.json'))
print("JOB 2 (HCDR123) request:", json.dumps({k: m2['request'][k] for k in ('chains_to_design','residue_positions_to_design','generation_count','sampling_temperature')}))
print("JOB 2 fixed chains:", m2.get('fixed_chains_by_pdb'))
print()

def load(path):
    with open(path) as f:
        return list(csv.DictReader(f))

h3 = load(f'{base}/_hcdr3/antibmpnn_results.csv')
h123 = load(f'{base}/_hcd123/antibmpnn_results.csv')
print(f"HCDR3-only samples: {len(h3)}, HCDR123 samples: {len(h123)}")

def check(rows, name, mask_ranges):
    """mask_ranges: list of (start,end) 1-based inclusive on VH"""
    ok_vl, ok_len, ok_mask, ok_fixed = 0, 0, 0, 0
    for r in rows:
        vh, vl = r['heavy_chain'], r['light_chain']
        if vl == REF_VL: ok_vl += 1
        if len(vh) == len(REF_VH): ok_len += 1
        # check non-mask positions identical
        mask = set()
        for s,e in mask_ranges:
            mask.update(range(s, e+1))
        diff = [i+1 for i in range(len(REF_VH)) if vh[i] != REF_VH[i]]
        if all(d in mask for d in diff): ok_mask += 1
        # framework = non-mask
    print(f"{name}: VL preserved {ok_vl}/{len(rows)}, VH length OK {ok_len}/{len(rows)}, edits confined to mask {ok_mask}/{len(rows)}")

check(h3, "HCDR3-only", [(97,111)])
check(h123, "HCDR123", [(26,33),(51,58),(97,111)])

# quick sanity: designed CDRs for first samples (1-based positions)
def cdr(vh, s, e): return vh[s-1:e]
print()
print("Native HCDR3:", cdr(REF_VH,97,111))
print("Sample 1 HCDR3 (HCDR3-only run):", cdr(h3[0]['heavy_chain'],97,111))
print("Native HCDR1:", cdr(REF_VH,26,33), "HCDR2:", cdr(REF_VH,51,58))
print("Sample 1 HCDR1/2/3 (HCDR123 run):", cdr(h123[0]['heavy_chain'],26,33), cdr(h123[0]['heavy_chain'],51,58), cdr(h123[0]['heavy_chain'],97,111))
