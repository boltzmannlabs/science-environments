# Sequence-verify the Boltz2 reference model against the submitted Fv
three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
vh = "QVQLVQSGAEVKKPGASVKVSCKASGYSFTSSWIHWVKQAPGQGLEWMGEINPGNVRTNYNENFRNKVTMTVDTSISTAYMELSRLRSDDTAVYYCTVVFYGEPYFPYWGQGTLVTVSS"
vl = "QIVLTQSPGTLSLSPGERATMTCTASSSVSSSYFHWYQQKPGQAPRLWIYRTSRLASGVPDRFSGSGSGTDFTLTISRLEPEDAATYYCHQFHRSPLTFGAGTKLEIK"
seqs = {}
for line in open('/home/boltzmann10/.sci/workspace/outputs/task015_boltz2/reference/boltz_pdb/1_model_0.pdb'):
    if line.startswith(('ATOM','HETATM')) and line[17:20].strip() in three2one:
        cid = line[21]
        key = (cid, line[22:27])
        if key not in seqs.setdefault(cid, {}):
            seqs[cid][key] = three2one[line[17:20].strip()]
for cid in sorted(seqs):
    s = ''.join(seqs[cid][k] for k in seqs[cid])
    print(cid, len(s), 'match VH' if s==vh else ('match VL' if s==vl else f'NO-MATCH {s[:30]}...'))
