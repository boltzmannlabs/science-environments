import json
p='configs/task_004_lcat_reference_fab_cdrh3_reconstruction/run_006_agcdr_diff_gap_input_h3.json'
d=json.load(open(p))
d['use_subagent']=True
d['specialist_hierarchy']='antibody-specialist-v2 -> monoclonal-research-coordinator -> antibody-tool-scout-v2, antibody-workflow-scientist-v2, monoclonal-benchmark-analyst, monoclonal-evidence-reviewer-v2 (research/review only; scientific execution by MAIN)'
d['scientific_settings_location']='hashed execution records under alternatives_without_epitope_abgen_20261124/.execution/ and runs/; token totals not invented (recorded from actual session/billing receipts only)'
json.dump(d,open(p,'w'),indent=2)
print(json.dumps(d,indent=2))
