from igdesign.data.annotate import annotate_chain
VH="QVQLVQSGAEVKKPGSSVKVSCRASGDSFSRKYGISWVRQAPGQGFEWMGTIMPIVGLTTSAQKFQGRVTITADKSTSTAHMELNSLTSEDTAIYYCARDEIIGARPHWFDSWGQGTLVTVS"
VL="EIVMTQSPAIMSVSPGKRATLSCRASQSVSSNLAWYQRKPGQAPRLLIYGSSTRATGIPARFSGSGSGTEFTLTISSLQSEDFAVYYCLQYYNWPRTFGQGTKVEI"
for name,seq in (("VH",VH),("VL",VL)):
    ann=annotate_chain(seq)
    regions=ann["aa_regions"]
    out={}
    for k,v in regions.items():
        rk=k.split("_")[1] if "_" in k else k
        # positions are lists of 1-based indices into the sequence
        out[rk]=[min(v),max(v),len(v)]
    print(name, {k:out[k] for k in sorted(out)})
    cdrs={k:out[k] for k in out if "cdr" in k}
    print(name, "CDR spans (1-based, len):", cdrs)
