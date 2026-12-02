from igdesign.data.structure_analysis import annotate_chain
VH="QVQLVQSGAEVKKPGSSVKVSCRASGDSFSRKYGISWVRQAPGQGFEWMGTIMPIVGLTTSAQKFQGRVTITADKSTSTAHMELNSLTSEDTAIYYCARDEIIGARPHWFDSWGQGTLVTVS"
VL="EIVMTQSPAIMSVSPGKRATLSCRASQSVSSNLAWYQRKPGQAPRLLIYGSSTRATGIPARFSGSGSGTEFTLTISSLQSEDFAVYYCLQYYNWPRTFGQGTKVEI"
for name,seq in (("VH",VH),("VL",VL)):
    ann=annotate_chain(seq)
    regions=ann["aa_regions"]
    out={}
    for k,v in regions.items():
        rk=k.split("_",1)[1]
        out[rk]=[min(v),max(v),len(v)]
    cdrs={k:tuple(out[k]) for k in sorted(out) if "cdr" in k}
    print(name, "CDR spans (1-based in full seq: min,max,len):", cdrs)
