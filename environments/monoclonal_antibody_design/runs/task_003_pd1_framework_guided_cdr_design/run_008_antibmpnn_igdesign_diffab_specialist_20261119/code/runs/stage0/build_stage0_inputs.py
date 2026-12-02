#!/usr/bin/env python3
"""S0.prep: build paired VH/VL + PD-1 input for Protenix stage-0 complex prediction.
Construct per workflow_plan.json WP-task003-v1:
  VH = Table-1 FRs (Chothia order) + germline CDR-H1/H2 + gly/ser CDR-H3 placeholder (118 aa)
  VL = Table-1 FRs + germline CDR-L1/L2 + gly/ser CDR-L3 placeholder (108 aa)
  PD-1 = Q15116 mature residues 25-150 (126 aa), 4ZQK-chain-B context.
Writes: inputs/stage0_complex_input.json (Protenix tasks), inputs/stage0_sequences.fasta,
        inputs/stage0_input_manifest.json (sha256 + numbering map). Asserts FR bytes/lengths.
"""
import hashlib, json, os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
INP = os.path.join(ROOT, "inputs")
os.makedirs(INP, exist_ok=True)

FR = {
    "FR-H1": "EVQLLESGGGLVQPGGSLRLSCAAS",
    "FR-H2": "AMSWVRQAPGKGLEWVSAI",
    "FR-H3": "TYYADSVKGRFTISRDNSKNTLYLQMNSLRAEDTAVYYCAK",
    "FR-H4": "WGQGTLVTVSS",
    "FR-L1": "DIQMTQSPSTLSASVGDRVTITC",
    "FR-L2": "WYQQKPGKAPKLLIY",
    "FR-L3": "GVPSRFSGSGSGTEFTLTISSLQPDDFATYYC",
    "FR-L4": "FGQGTKVEIK",
}
CDR_GERMLINE = {"CDR-H1": "GFTFSSY", "CDR-H2": "SGSGGS", "CDR-L1": "RASQSISSWLA", "CDR-L2": "DASSLES"}
PLACEHOLDER = {"CDR-H3": "GGGSGGGSS", "CDR-L3": "GGGSGGGSGS"}  # protocol constants, redesigned in every lane

VH = "".join([FR["FR-H1"], CDR_GERMLINE["CDR-H1"], FR["FR-H2"], CDR_GERMLINE["CDR-H2"],
              FR["FR-H3"], PLACEHOLDER["CDR-H3"], FR["FR-H4"]])
VL = "".join([FR["FR-L1"], CDR_GERMLINE["CDR-L1"], FR["FR-L2"], CDR_GERMLINE["CDR-L2"],
              FR["FR-L3"], PLACEHOLDER["CDR-L3"], FR["FR-L4"]])

# sequential position arithmetic (1-based, plan) - assert
h3_start = len(FR["FR-H1"]) + 7 + len(FR["FR-H2"]) + 6 + len(FR["FR-H3"]) + 1          # 99
l3_start = len(FR["FR-L1"]) + 11 + len(FR["FR-L2"]) + 7 + len(FR["FR-L3"]) + 1          # 89
assert len(VH) == 118 and len(VL) == 108, (len(VH), len(VL))
assert h3_start == 99 and VH[98:107] == PLACEHOLDER["CDR-H3"]
assert l3_start == 89 and VL[88:98] == PLACEHOLDER["CDR-L3"]

# PD-1 mature 25-150 from UniProt Q15116 flat file
txt = open("/home/boltzmann10/MONOCLONAL_SUBAGENT/task_003_pd1_framework_guided_cdr_design/research/sources/Q15116.txt").read()
sq_block = txt.split("SQ   SEQUENCE")[1].split("//")[0]
seq_lines = sq_block.strip().splitlines()[1:]            # drop the "288 AA; MW; CRC64" header line
full = re.sub(r"\s+", "", "".join(seq_lines))
assert len(full) == 288 and full.startswith("MQIPQAPWPVVWAVLQLGWR"), (len(full), full[:20])
PD1 = full[24:150]  # mature residues 25-150
# residue 25 = L (signal peptide 1-24; "PGWFLDSPDR" is residues 21-30), residue 150 = E
assert len(PD1) == 126 and PD1.startswith("LDSPDRPWNP") and PD1.endswith("ELRVTERRAE"), PD1[:10]
# construct index i (1-based) <-> UniProt i+24; mask anchors F63, I134
assert PD1[63 - 25] == "F" and PD1[134 - 25] == "I"

AA = set("ACDEFGHIKLMNPQRSTVWY")
assert set(VH) <= AA and set(VL) <= AA and set(PD1) <= AA

tasks = [{
    "name": "stage0_fab_pd1",
    "sequences": [
        {"proteinChain": {"count": 1, "sequence": VH}},   # chain H
        {"proteinChain": {"count": 1, "sequence": VL}},   # chain L
        {"proteinChain": {"count": 1, "sequence": PD1}},  # chain A (antigen)
    ],
}]

def sha256(p):
    return hashlib.file_digest(open(p, "rb"), "sha256").hexdigest()

jpath = os.path.join(INP, "stage0_complex_input.json")
fpath = os.path.join(INP, "stage0_sequences.fasta")
json.dump(tasks, open(jpath, "w"), indent=1)
with open(fpath, "w") as f:
    f.write(">stage0_VH framework=IGHV3-23*01 table1 CDR-H3=placeholder\n%s\n" % VH)
    f.write(">stage0_VL framework=IGKV1-5*01 table1 CDR-L3=placeholder\n%s\n" % VL)
    f.write(">stage0_PD1 Q15116_mature_25-150 4ZQK_chainB_context\n%s\n" % PD1)

manifest = {
    "node": "S0.prep", "built_utc": os.popen("date -u +%FT%TZ").read().strip(),
    "construct": {
        "VH": {"len": len(VH), "CDR-H3_seq_1based": [99, 107], "sequence": VH},
        "VL": {"len": len(VL), "CDR-L3_seq_1based": [89, 98], "sequence": VL},
        "PD1": {"len": len(PD1), "uniprot": "Q15116", "mature_range": [25, 150],
                "map": "construct_index_i (1-based) == UniProt i+24", "sequence": PD1},
    },
    "framework_provenance": "PMC12815924 Table 1 (Chothia); IGHV3-23*01/IGKV1-5*01-consistent",
    "files": {os.path.basename(p): {"sha256": sha256(p), "bytes": os.path.getsize(p)}
              for p in (jpath, fpath)},
}
mpath = os.path.join(INP, "stage0_input_manifest.json")
json.dump(manifest, open(mpath, "w"), indent=1)
print("OK VH=%d VL=%d PD1=%d; wrote %s" % (len(VH), len(VL), len(PD1), INP))
for p in (jpath, fpath, mpath):
    print(" ", os.path.basename(p), sha256(p)[:16])
