import json
from igdesign.data.structure_analysis import annotate_chain
VH="QVQLVQSGAEVKKPGSSVKVSCRASGDSFSRKYGISWVRQAPGQGFEWMGTIMPIVGLTTSAQKFQGRVTITADKSTSTAHMELNSLTSEDTAIYYCARDEIIGARPHWFDSWGQGTLVTVS"
VL="EIVMTQSPAIMSVSPGKRATLSCRASQSVSSNLAWYLRKPGQAPRLLIYDASTRATGIPARFSGSGSGTEFTLTISSLQSEDFAVYYCQQYNNWPRTFGQGTKVEIK"
# correct VL from verified memory
VL="EIVMTQSPAIMSVSPGKRATLSCRASQSVSSNLAWYQRKPGQAPRLLIYGSSTRATGIPARFSGSGSGTEFTLTISSLQSEDFAVYYCLQYYNWPRTFGQGTKVEI"
for name,seq in (("VH",VH),("VL",VL)):
    ann=annotate_chain(seq)
    regions=ann["aa_regions"]
    out={}
    for k,v in regions.items():
        rk=k.split("_",1)[1]
        out[rk]=sorted(v)
    print(f"== {name} ==")
    for rk in sorted(out):
        if "cdr" in rk:
            print(f"  {rk}: 1-based {out[rk][0]}..{out[rk][-1]} n={len(out[rk])} | 0-based (IgDesign cfg) {out[rk][0]-1}..{out[rk][-1]-1}")
            print(f"    positions list (0-based): {out[rk]} -> {[p-1 for p in out[rk]]}")
            print(f"    residues: {''.join(seq[p-1] for p in out[rk])}")
