"""W2.prep: verify 0-based IMGT design positions for CDR-H3/L3 via IgDesign's own annotate path.

Uses igdesign.data.structure_analysis.annotate_chain (ANARCI IMGT) exactly as
PdbAntibodyDataset.add_immunoglobulin does, on the sequences parsed from
stage0_complex.pdb by the dataset's own PDBParserAnnotator. Success criterion:
the cdr3 slices of the truncated variable domains reproduce the stage-0
placeholder CDRs byte-exactly (H3=GGGSGGGSS, L3=GGGSGGGSGS).
"""
import json
import sys
import hashlib
from datetime import datetime, timezone

IGD_SRC = "/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/src"
sys.path.insert(0, IGD_SRC)

from igdesign.data.pdb_parser import PDBParserAnnotator  # noqa: E402
from igdesign.data.structure_analysis import annotate_chain  # noqa: E402

PDB = "/home/boltzmann10/MONOCLONAL_SUBAGENT/task_003_pd1_framework_guided_cdr_design/runs/W2_igdesign/inputs/stage0_complex.pdb"
OUT = "/home/boltzmann10/MONOCLONAL_SUBAGENT/task_003_pd1_framework_guided_cdr_design/runs/W2_igdesign/inputs/w2_region_map.json"

EXPECT = {"H": {"cdr": "GGGSGGGSS", "len": 9}, "L": {"cdr": "GGGSGGGSGS", "len": 10}}

parser = PDBParserAnnotator(verbal_flag=False)
result = {"generated_utc": datetime.now(timezone.utc).isoformat(), "pdb": PDB, "chains": {}}
ok = True
for chain, key in (("H", "heavy"), ("L", "light")):
    parsed = parser.parse_PDB(PDB, chain)
    seq = parsed["sequence"]
    ann = annotate_chain(seq)
    regions = ann["aa_regions"]  # 0-based [start,end) into FULL parsed chain seq
    start, end = regions["imgt_fwr1"][0], regions["imgt_fwr4"][1]
    trunc = seq[start:end]
    shifted = {k: (v[0] - start, v[1] - start) for k, v in regions.items()}
    h3s, h3e = shifted["imgt_cdr3"]
    cdr_slice = trunc[h3s:h3e]
    expect = EXPECT[chain]["cdr"]
    match = cdr_slice == expect
    ok = ok and match and len(trunc) in (118, 108)
    result["chains"][key] = {
        "chain_id": chain,
        "full_parsed_len": len(seq),
        "anarci_chain_type": ann.get("anarci_chain_type"),
        "variable_domain_start_end_full_seq": [start, end],
        "truncated_len": len(trunc),
        "aa_regions_shifted_to_truncated": shifted,
        "cdr3_positions_0based_in_truncated": list(range(h3s, h3e)),
        "cdr3_slice": cdr_slice,
        "expected_placeholder": expect,
        "placeholder_match": match,
    }
    print(f"{key} ({chain}): len={len(seq)} trunc={len(trunc)} cdr3=[{h3s},{h3e}) "
          f"slice={cdr_slice} match={match}")

with open(PDB, "rb") as fh:
    result["pdb_sha256"] = hashlib.file_digest(fh, "sha256").hexdigest()
result["verification"] = "PASS" if ok else "FAIL"
result["criterion"] = ("annotate-derived imgt_cdr3 slices of truncated variable domains "
                       "byte-match stage-0 placeholder CDRs (H3 9aa, L3 10aa)")
with open(OUT, "w") as fh:
    json.dump(result, fh, indent=2)
print("verification:", result["verification"])
sys.exit(0 if ok else 1)
