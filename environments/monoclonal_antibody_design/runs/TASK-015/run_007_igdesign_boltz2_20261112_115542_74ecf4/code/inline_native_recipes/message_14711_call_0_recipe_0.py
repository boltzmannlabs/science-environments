import zipfile, os, json, glob
mp = {"pdbs_outputs-2.zip":"reference","pdbs_outputs-3.zip":"hcdr3_032","pdbs_outputs-4.zip":"hcdr3_006",
      "pdbs_outputs-5.zip":"hcdr3_019","pdbs_outputs-6.zip":"hcdr123_046","pdbs_outputs-7.zip":"hcdr123_073",
      "pdbs_outputs-8.zip":"hcdr123_065"}
outdir = "/home/boltzmann10/.sci/cache/scratch/boltz2_panel/pdbs"
for z, name in mp.items():
    d = os.path.join(outdir, name)
    os.makedirs(d, exist_ok=True)
    with zipfile.ZipFile(os.path.join("/home/boltzmann10/.sci/workspace/outputs", z)) as zf:
        zf.extractall(d)
    pdbhits = sorted(glob.glob(os.path.join(d, "**", "*.pdb"), recursive=True))
    print(name, "->", [os.path.relpath(p, d) for p in pdbhits])
