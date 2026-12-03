import json, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
# Build renumbered two-chain complex for StaB-ddG: chains A=Fv (A+B merged? contract wants interface chains A and B).
# Mutate chain = the antibody chain. Simplest valid layout: chain A = VH+VL as one polymer won't work (two polymers).
# Use chain A = antigen? No: mutations are on the antibody. Layout: A = VH, B = antigen? VL lost.
# Better: A = VH+VL concatenated as a single chain with a 5-residue Gly-Ser linker? That changes the science.
# Contract: 'the complex should contain chains A and B' - for an Fv-antigen, the natural mapping is A=antibody(H+L merged not possible).
# Decision: run StaB-ddG on VH:antigen (chains A=VH, B=antigen) with mutations L58D on VH; run a second job for VL:antigen (A=VL, B=antigen) with Y91D. Disclose layout.
AA3to3 = {'A':'ALA','R':'ARG','N':'ASN','D':'ASP','C':'CYS','Q':'GLN','E':'GLU','G':'GLY','H':'HIS','I':'ILE','L':'LEU','K':'LYS','M':'MET','F':'PHE','P':'PRO','S':'SER','T':'THR','W':'TRP','Y':'TYR','V':'VAL'}
ctrl = json.load(open(ROOT/"inputs/controls.json"))
for pair, chain_key, muts in [("VH_ag", "VH", [58]), ("VL_ag", "VL", [91])]:
    out = ROOT/f"raw/stabddg/{pair}_AB.pdb"
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(ROOT/"raw/arms/CTRL-REF_complex.pdb") as f, open(out, "w") as g:
        for l in f:
            if l.startswith("ATOM"):
                ch = l[21]
                if ch == "A" and chain_key == "VH":
                    g.write(l[:21] + "A" + l[22:])   # already A
                elif ch == "B" and chain_key == "VL":
                    g.write(l[:21] + "A" + l[22:])   # VL becomes chain A
                elif ch == "C":
                    g.write(l[:21] + "B" + l[22:])   # antigen becomes chain B
                # else skip the other antibody chain
            elif l.startswith(("TER","END")):
                pass
        g.write("END\n")
    seq = ctrl["CTRL-REF"][chain_key]
    json.dump({"pdb": str(out), "chain": "A", "sequence": seq, "mutations": [str(m) for m in muts], "num_mutations": str(len(muts))}, open(ROOT/f"raw/stabddg/{pair}_payload.json","w"), indent=1)
    print(pair, "->", out.name, "len", len(seq), "muts", muts)
print("payloads ready")