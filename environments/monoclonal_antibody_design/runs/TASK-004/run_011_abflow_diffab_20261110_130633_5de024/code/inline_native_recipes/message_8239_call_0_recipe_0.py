
native = "AREGAAVRSFYYSYYGMDV"
contact_local = list(range(6,13))
cands = {
 'cdr_gen_9':'AREGGHSWESCRGYRRRRY',
 'cdr_gen_21':'ARHIHIQRTDGYLQAKQTV',
 'cdr_gen_4':'ARRTTAQSEPAKEVKKASV',
 'agcdr_19':'GHVGSGVTFDDTSGKSYDK',
 'agcdr_16':'FSGNVQTRPDNSLKTSSSD',
 'agcdr_9':'AGTQTSSTGNKLAKSYTQE',
}
out={}
for k,s in cands.items():
    matches = sum(1 for i in contact_local if s[i]==native[i])
    out[k]=round(matches/7,4)
    print(f"{k}: CAAR={matches}/7={matches/7:.4f}")
import json; json.dump(out, open('/home/boltzmann10/.sci/cache/scratch/lcat_task/caar_new.json','w'), indent=1)
