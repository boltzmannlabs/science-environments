
vh = "QVQLVQSGAEVKKPGSSVKVSCRASGDSFSRKYGIWVRQAPGQGFEWMGTIMIVGLTTSAQKFQGRVTITADKSTSTAHMELTSEDTAIYYCARDEIIGADSWGQGTLVTVS"
cdh3 = "ARDEIIGADS"
i = vh.find(cdh3)
print("VH len:", len(vh))
print("CDR-H3 1-based start:", i+1, "end:", i+len(cdh3))
print("CDR-H3 context:", vh[max(0,i-3):i+len(cdh3)+3])
# Kabat CDR-H3 is 95-102 (8 res) but this is 10 res (ARDEIIGADS). 
# The C before is the FR3 conserved Cys; the W after starts FR4.
# Let's also verify CDR-H1/H2 positions (IMGT) for reference
# CDR-H1 (IMGT 31-35b): CRASGDSFSR -> find "CRASGDSFSR"
h1 = vh.find("CRASGDSFSR")
print("CDR-H1 region (CRASGDSFSR) 1-based:", h1+1, "to", h1+10)
# CDR-H2 (IMGT 50-65): KYGIWVRQAPGQ -> "KYGIWVRQAPGQ"
h2 = vh.find("KYGIWVRQAPGQ")
print("CDR-H2 region (KYGIWVRQAPGQ) 1-based:", h2+1, "to", h2+12)
