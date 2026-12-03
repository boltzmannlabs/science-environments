from pathlib import Path
p = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution/run_002_igdesign_codesign/code/s8_bundle.py")
t = p.read_text()
t = t.replace('''    for x in rg["ranking"]:
        w.writerow([x["rank"], x["candidate_id"], by_id[x["candidate_id"]]["n_mutations"], x["mean_dG"], x["mean_pair_iptm"],
                    x["recall_A"], x["B"], x["C"], x["clashes"], x["delta_dG_vs_ref"], x["delta_iptm_vs_ref"], ""])''',
'''    for i, x in enumerate(rg["ranking"], 1):
        w.writerow([i, x["candidate_id"], by_id[x["candidate_id"]]["n_mutations"], x["mean_dG"], x["mean_pair_iptm"],
                    x["recall_A"], x["B"], x["C"], x["clashes"], x["delta_dG_vs_ref"], x["delta_iptm_vs_ref"], ""])''')
t = t.replace('''rank_of = {x["candidate_id"]: i for i, x in enumerate(rg["ranking"], 1)}''',
              '''rank_of = {x["candidate_id"]: i for i, x in enumerate(rg["ranking"], 1)}
rank_map = rank_of''')
p.write_text(t)
print("fixed rank handling")
