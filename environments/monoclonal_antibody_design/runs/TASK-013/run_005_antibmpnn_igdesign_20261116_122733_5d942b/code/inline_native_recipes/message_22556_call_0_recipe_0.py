import csv, json
REF_VH = "QVQLVQSGAEVKKPGASVKVSCKASGYIFSNYWIQWVRQAPGQGLEWMGEILPGSGSTEYTENFKDRVTMTRDTSTSTVYMELSSLRSEDTAVYYCARYFFGSSPNWYFDVWGQGTLVTVSS"
REF_VL = "DIQMTQSPSSLSASVGDRVTITCGASENIYGALNWYQQKPGKAPKLLIYGATNLADGVPSRFSGSGSGTDFTLTISSLQPEDFATYYCQNVLNTPLTFGQGTKVEIK"
def load(p):
    rows = list(csv.DictReader(open(p)))
    return rows
for scope, mask in [("hcdr3only", set(range(97,112))), ("hcdr123", set(range(26,34))|set(range(51,59))|set(range(97,112)))]:
    rows = load(f"{scope}_unpacked/antibmpnn_results.csv")
    print(f"== {scope}: {len(rows)} rows; cols: {list(rows[0].keys())[:6]}")
    print("   metrics file:", open(f"{scope}_unpacked/antibmpnn_generation_metrics.csv").read().splitlines()[:2])
    # find sequence columns
    r0 = rows[0]
    for k,v in r0.items():
        if v and len(v) > 50 and set(v.upper()) <= set("ACDEFGHIKLMNPQRSTVWY"):
            print(f"   seqcol {k}: len {len(v)}")
