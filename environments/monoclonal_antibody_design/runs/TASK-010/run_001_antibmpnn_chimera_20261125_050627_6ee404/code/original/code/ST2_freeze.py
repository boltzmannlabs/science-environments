#!/usr/bin/env python3
"""ST2: prospective rank by frozen generator-intrinsic rule and hash-freeze the
candidate set BEFORE any evaluator call. Independence test recorded."""
import os, sys, json, hashlib
NR=os.environ.get("TASK_ROOT","/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z")
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
gen=json.load(open(f"{NR}/runs/generation/candidates.json"))
freeze=json.load(open(f"{NR}/work/prospective_freeze.json"))
cands=list(gen["candidates"])
assert cands, "no generated candidates"
# Frozen rule: generator-intrinsic score (AntiBMPNN header) descending; ties by generation order (seed order, file order)
for i,c in enumerate(cands):
    c["generation_order"]=i
    c["intrinsic_score"]=c.get("generator_score")
    if c["intrinsic_score"] is None: c["intrinsic_score"]=-1e9
cands.sort(key=lambda c:(-c["intrinsic_score"],c["generation_order"]))
for rank,c in enumerate(cands,1): c["prospective_rank"]=rank
# independence test: strip comments and docstrings, then look for evaluator-truth reads
import ast, io, tokenize
src=open(f"{NR}/code/ST1_generate.py").read()
try:
    tree=ast.parse(src)
    exec_lines=set()
    for node in ast.walk(tree):
        if isinstance(node,(ast.Import,ast.ImportFrom,ast.Assign,ast.Call,ast.Attribute,ast.Name,ast.Subscript)):
            exec_lines.add(getattr(node,'lineno',0))
    code_lines="\n".join(l for i,l in enumerate(src.splitlines(),1) if i in exec_lines and not l.strip().startswith('#'))
except Exception:
    code_lines=src
forbidden=["native_truth_evaluator_only","verified_inputs.json","evaluation_metrics","arDLRTGPFDY".lower()]
leaks=[t for t in forbidden if t in code_lines.lower()]
indep={"test":"no native-reference/evaluator-truth file read by generation executable statements",
       "tokens_found":leaks,"independent":len(leaks)==0,
       "candidate_set_sha256":hashlib.sha256(json.dumps([{k:c[k] for k in ('candidate_id','designed_full_heavy','intrinsic_score','prospective_rank')} for c in cands],sort_keys=True).encode()).hexdigest(),
       "rule":"intrinsic generator score desc; ties by generation order; frozen before any evaluator metric",
       "note":"No evaluator metric (AAR/CAAR/RMSD/Fnat/DockQ/EpiF1) used for prospective rank; retrospective best-of-K computed later, separately."}
os.makedirs(f"{NR}/runs/freeze",exist_ok=True)
out={"stage":"ST2_freeze_rank","n_candidates":len(cands),"frozen_at":__import__('datetime').datetime.now(__import__('datetime').timezone.utc).isoformat(),
     "candidates":cands,"independence_test":indep}
p=f"{NR}/runs/freeze/frozen_shortlist_v2.json";json.dump(out,open(p,'w'),indent=2)
q=f"{NR}/runs/freeze/independence_test_v2.json";json.dump(indep,open(q,'w'),indent=2)
print(json.dumps({"artifact":p,"sha256":sha(p),"n":len(cands),"independent":indep["independent"],"leaks":leaks},indent=2))
