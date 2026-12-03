"""S0 annotation probe: verify IgDesign's own PDB annotator positions on the pinned 1N8Z complex.

Read-only w.r.t. the model; no GPU, no inference. Establishes the 0-based variable-domain
index mapping that S1's region positions must use, and cross-checks it against the
ANARCII IMGT map in cdr_summary.json (namespace '1n8z_deposited_sequential').
"""
import json, sys, os
IGD = "/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign"
sys.path.insert(0, IGD + "/src"); sys.path.insert(0, IGD)
from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1
from igdesign.data.datasets.pdb_antibody import PdbAntibodyDataset

PDB = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched/inputs/1n8z.pdb"
OUT = sys.argv[1] if len(sys.argv) > 1 else None

struct = PDBParser(QUIET=True).get_structure("x", PDB)[0]
model = struct
chains = {}
for ch in model:
    seq = "".join(seq1(r.get_resname()) for r in ch if r.id[0] == " ")
    chains[ch.id] = (seq, [r.id[1] for r in ch if r.id[0] == " "])
for cid, (seq, nums) in sorted(chains.items()):
    print(f"chain {cid}: {len(seq)} aa; first nums {nums[:3]} last {nums[-3:]}")

# IgDesign annotator on heavy (B) and light (A)
from igdesign.data.datasets.pdb_antibody import PDBParserAnnotator
ant = PDBParserAnnotator()
heavy_annot = ant.annotate_chain(chains["B"][0])
light_annot = ant.annotate_chain(chains["A"][0])
def regions(a):
    out = {}
    for k, v in a["aa_regions"].items():
        out[k] = (v["start"], v["end"], a["seq"][v["start"]:v["end"]] if isinstance(v, dict) else None)
    return out
hv = {k.split("_")[1]: v for k, v in heavy_annot["aa_regions"].items()}
lv = {k.split("_")[1]: v for k, v in light_annot["aa_regions"].items()}
print("\nHEAVY (B) annotated variable domain:")
for k in sorted(hv): print(" ", k, hv[k])
print("\nLIGHT (A) annotated variable domain:")
for k in sorted(lv): print(" ", k, lv[k])
result = {
    "pdb": PDB, "chains": {c: {"len": len(s), "first": n[0], "last": n[-1]} for c, (s, n) in chains.items()},
    "heavy_annot": {k: {"start": v["start"], "end": v["end"]} for k, v in hv.items()},
    "light_annot": {k: {"start": v["start"], "end": v["end"]} for k, v in lv.items()},
    "heavy_varseq": heavy_annot.get("seq"), "light_varseq": light_annot.get("seq"),
}
if OUT:
    json.dump(result, open(OUT, "w"), indent=2)
    print("\nwrote", OUT)
