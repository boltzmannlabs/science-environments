"""S0 annotation probe v2: IgDesign's own ANARCI annotator on the pinned 1N8Z chains.

Establishes: (i) variable-domain truncation window per chain, (ii) 0-based index of every
declared mask position inside the truncated variable domain (what S1 region positions use),
(iii) cross-check vs the dossier ANARCII map (cdr_summary.json).
CPU only, no model.
"""
import json, sys
IGD = "/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign"
sys.path.insert(0, IGD + "/src"); sys.path.insert(0, IGD)
from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1
from igdesign.data.structure_analysis import annotate_chain

PDB = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched/inputs/1n8z.pdb"
OUT = sys.argv[1]
model = PDBParser(QUIET=True).get_structure("x", PDB)[0]
chains = {}
for ch in model:
    res = [r for r in ch if r.id[0] == " "]
    chains[ch.id] = ("".join(seq1(r.get_resname()) for r in res), [r.id[1] for r in res])

res = {"pdb": PDB, "chains": {}}
MASK = {"B": [[26, 33], [51, 58], [97, 109]], "A": [[27, 32], [50, 52], [89, 97]]}
DIS = {"B": [22, 96], "A": [23, 88]}
for cid, role in (("B", "heavy"), ("A", "light")):
    seq, nums = chains[cid]
    ann = annotate_chain(seq)
    regs = ann["aa_regions"]  # keys like imgt_fwr1 -> [start, end)
    fwr1s, fwr4e = regs["imgt_fwr1"][0], regs["imgt_fwr4"][1]
    varseq = seq[fwr1s:fwr4e]
    c = {"full_len": len(seq), "var_start_1based_num": nums[fwr1s], "var_end_1based_num": nums[fwr4e - 1],
         "var_len": len(varseq), "varseq": varseq,
         "imgt_regions_fullchain_0based": {k.split("_")[1]: v for k, v in regs.items()},
         "chain_type": ann.get("anarci_chain_type"), "species": ann.get("anarci_species")}
    # mask positions in deposited 1-based numbering -> 0-based in variable domain
    pos_map = []
    for a, b in MASK[cid]:
        for p in range(a, b + 1):
            idx = nums.index(p)  # 0-based full-chain index
            cdr_imgs = [k.split("_")[1] for k, v in regs.items() if k.startswith("imgt_cdr") and v[0] <= idx < v[1]]
            pos_map.append({"deposited": p, "fullchain_idx0": idx, "var_idx0": idx - fwr1s,
                            "aa": seq[idx], "imgt_cdr": cdr_imgs[0] if cdr_imgs else "FRAMEWORK"})
    c["mask_positions"] = pos_map
    c["protected_cys"] = [{"deposited": p, "var_idx0": nums.index(p) - fwr1s, "aa": seq[nums.index(p)]} for p in DIS[cid]]
    c["var_idx0_cdr_windows"] = {}
    for k, v in regs.items():
        if k.startswith("imgt_cdr"):
            c["var_idx0_cdr_windows"][k.split("_")[1]] = [v[0] - fwr1s, v[1] - fwr1s]
    res["chains"][cid] = c
json.dump(res, open(OUT, "w"), indent=2)
for cid in ("B", "A"):
    c = res["chains"][cid]
    print(f"chain {cid}: full {c['full_len']} -> var {c['var_len']} (deposited {c['var_start_1based_num']}..{c['var_end_1based_num']})")
    print("  CDR windows var_idx0:", c["var_idx0_cdr_windows"])
    bad = [m for m in c["mask_positions"] if m["imgt_cdr"] == "FRAMEWORK"]
    print("  mask positions landing in FRAMEWORK:", bad)
    print("  protected Cys var_idx0:", c["protected_cys"])
print("wrote", OUT)
