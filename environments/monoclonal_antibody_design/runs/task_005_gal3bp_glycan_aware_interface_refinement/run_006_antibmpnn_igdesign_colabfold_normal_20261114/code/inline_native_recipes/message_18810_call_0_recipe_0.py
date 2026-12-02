# Verify 1-based sequence indices vs structure numbering for the mask
# chain B (VL) residues in structure: sequential 1..106?
import json
vh="QVQLVQSGAEVKKPGSSVKVSCRASGDSFSRKYGISWVRQAPGQGFEWMGTIMPIVGLTTSAQKFQGRVTITADKSTSTAHMELNSLTSEDTAIYYCARDEIIGARPHWFDSWGQGTLVTVS"
vl="EIVMTQSPAIMSVSPGKRATLSCRASQSVSSNLAWYQRKPGQAPRLLIYGSSTRATGIPARFSGSGSGTEFTLTISSLQSEDFAVYYCLQYYNWPRTFGQGTKVEI"
d=json.load(open("interface_map_ref_rank1.json"))
m=d["cdr_position_map_1based"]
for k in ("H1","H2","H3","L1","L2","L3"):
    v=m[k]
    print(k, "1-based:", v[0],"-",v[-1], "n=",len(v))
# The AntiBMPNN tool numbers residues 1..len(chain) — my mask used IMGT-mapped indices
# which for L3 (105-113) came from ANARCI gaps. Chain B has 106 residues -> max index 106.
# Clamp/recompute: L3 last index?
print("VL len", len(vl), "VH len", len(vh))
