import json
plan=json.load(open('.execution/plan.json'))
res={
 "S_igdesign_hcdr3_gen": {"cpu":8,"ram_mb":24000,"gpu":True},
 "S_igdesign_hcdr3_aar": {"cpu":1,"ram_mb":512,"gpu":False},
 "S_igdesign_hcdr123_gen": {"cpu":8,"ram_mb":24000,"gpu":True},
 "S_igdesign_hcdr123_aar": {"cpu":1,"ram_mb":512,"gpu":False},
 "S_antibmpnn_hcdr3": {"cpu":1,"ram_mb":512,"gpu":False},
 "S_antibmpnn_hcdr123": {"cpu":1,"ram_mb":512,"gpu":False},
 "S_boltz2_panel": {"cpu":1,"ram_mb":512,"gpu":False},
 "S_boltz2_predict": {"cpu":8,"ram_mb":24000,"gpu":True},
 "S_boltz2_metrics": {"cpu":2,"ram_mb":2048,"gpu":False},
 "S_benchmark_comparison": {"cpu":1,"ram_mb":512,"gpu":False},
}
for s in plan['stages']:
    if s['kind']=='local': s['resources']=res[s['id']]
json.dump(plan, open('.execution/plan.json','w'), indent=1)
print("resources attached")
