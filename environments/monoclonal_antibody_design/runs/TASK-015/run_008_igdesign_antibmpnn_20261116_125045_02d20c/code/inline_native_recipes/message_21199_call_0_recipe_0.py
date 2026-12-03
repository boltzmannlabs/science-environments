correct_vl = "QIVLTQSPGTLSLSPGERATMTCTASSSVSSSYFHWYQQKPGQAPRLWIYRTSRLASGVPDRFSGSGSGTDFTLTISRLEPEDAATYYCHQFHRSPLTFGAGTKLEIK"
submitted_vl = "QIVLTQSPGTLSLSPGERATMTCTASSSVSSSYFHWYQQKPGQAPRLWIYRTSRLASGGVDRFSGSGSGTDFTLTISRLEPEDAATYYCHQFHRSPLTFGAGTKLEIK"
print("match:", correct_vl == submitted_vl, "| lens:", len(correct_vl), len(submitted_vl))
for i,(a,b) in enumerate(zip(correct_vl, submitted_vl)):
    if a!=b: print("first diff at", i, a, b); break
