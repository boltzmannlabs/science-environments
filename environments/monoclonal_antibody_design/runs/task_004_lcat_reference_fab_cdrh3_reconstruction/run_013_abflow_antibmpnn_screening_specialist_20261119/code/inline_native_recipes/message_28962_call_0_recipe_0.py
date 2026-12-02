import json
tot_raw=tot_uni=0
for lane in ['wf1_abflow','wf2_diffab','wf3_antibmpnn']:
    m=json.load(open(f'runs/{lane}/candidates_freeze.json'))
    # find count fields robustly
    def find(d,keys,acc):
        if isinstance(d,dict):
            for k,v in d.items():
                if k in keys and isinstance(v,(int,float)): acc[k]=v
                else: find(v,keys,acc)
        elif isinstance(d,list):
            for x in d: find(x,keys,acc)
    acc={}; find(m,{'n_candidates','n_raw','n_unique','unique_count','raw_count','num_candidates'},acc)
    print(lane, acc)
