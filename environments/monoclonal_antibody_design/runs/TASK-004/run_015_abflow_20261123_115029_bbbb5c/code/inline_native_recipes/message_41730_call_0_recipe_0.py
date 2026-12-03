import json
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/research/'
ws=json.load(open(R+'antibody_workflow_scientist_v2.research.json'))
rv=json.load(open(R+'monoclonal_evidence_reviewer_v2.preflight_review.json'))
sc=json.load(open(R+'antibody_tool_scout_v2.research.json'))
ba=json.load(open(R+'monoclonal_benchmark_analyst.research.json'))

def keys(d,p=''):
    if isinstance(d,dict):
        for k,v in d.items():
            print(p+k, type(v).__name__, (len(v) if isinstance(v,(list,dict,str)) else v))
print('=== workflow scientist top ==='); keys(ws)
print(); print('=== reviewer top ==='); keys(rv)
print(); print('=== scout top ==='); keys(sc)
print(); print('=== analyst top ==='); keys(ba)
