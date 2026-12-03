import json, csv
# Build complete candidates.csv with per-candidate rows from the pool JSONs
m = json.load(open('pd1_results/metrics.json'))
pool = json.load(open('antibmpnn_pool.json'))
rf = json.load(open('rf_antibody_pool.json'))
print('antibmpnn_pool type:', type(pool).__name__, len(pool) if hasattr(pool,'__len__') else '')
print('rf pool type:', type(rf).__name__, len(rf) if hasattr(rf,'__len__') else '')
print(json.dumps(pool if isinstance(pool,list) else pool, default=str)[:500])
print('---RF---')
print(json.dumps(rf if isinstance(rf,list) else rf, default=str)[:500])
