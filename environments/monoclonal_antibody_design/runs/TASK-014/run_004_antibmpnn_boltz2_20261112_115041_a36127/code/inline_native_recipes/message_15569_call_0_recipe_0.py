import json
BR = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign/bench_run"
ls = json.load(open(f"{BR}/local_scores.json"))
jobs = json.load(open(f"{BR}/complex_jobs.json"))
names = ["reference"] + [f"task014_{s}_{i:03d}" for s in ("hcdr3", "hcdr123") for i in (0, 1, 2)]
print(f"{'record':24s} {'flags':>5s} {'dev':>7s} {'solp':>6s} {'polyP':>7s} {'SAP':>7s} {'tm':>6s} {'tagg':>6s}")
for n in names:
    r = ls[n]
    print(f"{n:24s} {r['tap_flags']:5d} {r['developability']:7.4f} {r['solp_solubility']:6.3f} {r['polyx_polyreactivity_prob']:7.4f} {r['deepsp_SAP_pos']:7.3f} {r['abmelt_tm']:6.2f} {r['abmelt_tagg']:6.2f}")