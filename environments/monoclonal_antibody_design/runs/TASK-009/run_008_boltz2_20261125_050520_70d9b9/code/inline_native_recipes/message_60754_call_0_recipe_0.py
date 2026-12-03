import json, glob, os, csv
E="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design"
# Gather candidate scores from all 4 runs' benchmark_comparison.csv / metrics.csv
for run in sorted(os.listdir(E)):
    d=os.path.join(E,run)
    if not os.path.isdir(d): continue
    print("="*15,run)
    for fn in ["benchmark_comparison.csv","metrics.csv","shortlist.csv"]:
        p=os.path.join(d,fn)
        if os.path.exists(p):
            with open(p) as f:
                lines=[l.rstrip("\n") for l in f][:6]
            print(f"  --- {fn} ({sum(1 for _ in open(p))} lines):")
            for l in lines: print("     ",l[:220])
