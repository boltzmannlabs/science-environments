import json
top4 = json.load(open("/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_001_antibmpnn_matched/outputs_antibmpnn_run2/top4_selection.json"))
TREM2 = "TGHNTTVFQGVAGQSLQVSCPYDSMKHWGRRKAWCRQLGEKGPCQRVVSTHNLWLLSFLRRWNGSTAITDDTLGGTLTITLRNLQPHDAGLYQCQSLHGSEADTLRKVLVEVLADPLGTKHHHHHH"
LINKER = "GGGGSGGGGSGGGGS"
payloads = {}
for t in top4:
    scfv = "SM" + t["vh"] + LINKER + t["vl"]   # re-attach SM stub; = 245 aa
    assert len(scfv) == 245, len(scfv)
    name = f"task009_trem2_cand{t['cand']:02d}_boltz2"
    payloads[name] = [TREM2, scfv]
    print(name, "scFv len", len(scfv), "| muts H", len(t["muts_H"]), "L", len(t["muts_L"]), "| score", t["score"])
json.dump(payloads, open("/home/boltzmann10/.sci/cache/scratch/task009_boltz2_payloads.json", "w"), indent=1)
print("payloads written")
