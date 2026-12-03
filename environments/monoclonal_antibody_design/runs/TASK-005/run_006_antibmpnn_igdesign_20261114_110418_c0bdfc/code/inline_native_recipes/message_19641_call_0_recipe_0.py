from igdesign.data.pdb_parser import PDBParser as IP
p=IP()
f="/home/boltzmann10/.sci/cache/scratch/gal3bp_run/igdesign_input_complex.pdb"
for ch in "ABC":
    try:
        s=p.get_seqres_seq(f,ch)
        print(ch, "seqres len:", len(s), "start:", s[:20])
    except Exception as e:
        print(ch, "ERR:", str(e)[:200])
    try:
        seq,coords=p.parse_PDB(f,ch)
        print(ch, "parsed len:", len(seq))
    except Exception as e:
        print(ch, "parse ERR:", str(e)[:300])
