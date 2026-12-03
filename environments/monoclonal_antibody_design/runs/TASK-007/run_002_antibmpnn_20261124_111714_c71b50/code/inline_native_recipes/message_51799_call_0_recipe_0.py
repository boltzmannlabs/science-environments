import subprocess

task_dir = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
ledger = "/home/boltzmann10/anaconda3/bin/python /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"

def decide(fid, decision, reason, stages=""):
    s = f' --stages "{stages}"' if stages else ""
    r = subprocess.run(f'{ledger} --root "{task_dir}" decide --finding-id {fid} --decision {decision} --reason "{reason}"{s}',
                       shell=True, capture_output=True, text=True)
    ok = r.returncode == 0
    if not ok:
        print(fid, "RC", r.returncode, r.stdout.strip()[:120], r.stderr.strip()[:200])
    return ok

plan_stages = "P0,P1,P2,P3,G1,G2,G3,V1,V2,V3,PACK"
gen = "G1,G2,G3"
prop = "V2,PACK"

# AG findings — incorporated into preparation trunk
for fid in ["AG-001","AG-002","AG-003","AG-004","AG-005","AG-006","AG-009","AG-010"]:
    decide(fid, "incorporated", "Input identities, construct map, parent-vs-7RI1 distinction, interface context and numbering discipline carried into P0-P3 preparation trunk and bundle provenance.", "P0,P1,P2,P3")

decide("AG-007", "conflict_resolved" if False else "incorporated",
       "Both parent-model options retained; ordering decided in WS-002 (Boltz-2 de novo primary, 7RI1 template mutation as same-operation alternative).", "P1")

decide("AG-008", "incorporated", "Freeze gate implemented as stage P2 before any generation.", "P2")

# TS findings
for fid, st in [("TS-01",gen),("TS-02",gen),("TS-04","P1"),("TS-05",prop),("TS-06","V3"),("TS-07",""),("TS-08",gen)]:
    decide(fid, "incorporated",
           "Tool selection, weights-path constraints, parent-model route, PD engine identity, Boltz-2 optional scoring, catalog cross-check and resource feasibility reflected in stage designs.",
           st)

decide("TS-03", "inapplicable",
       "IgDesign CDR mode not promoted to a graph per WS-007: editable install broken to pruned scratch path and dataset contract unverified for light-chain-free VHH; retained only as conditional same-operation alternative requiring explicit MAIN qualification.", "")

# WS findings
for fid, st in [("WS-001",gen),("WS-002","P1"),("WS-003",gen),("WS-004","G1,G2,G3,V2,PACK"),("WS-005","G1,G2,G3,V1,V2"),("WS-006","PACK"),("WS-007",gen),("WS-008",gen)]:
    decide(fid, "incorporated", "Portfolio graphs, route ordering, generator-identity constraints, frozen pre-declaration set, controls, output layout, IgDesign conditionality and sibling-finding carryover adopted into the MAIN plan.", st)

# BA findings
for fid in ["BA-001","BA-002","BA-003","BA-004","BA-005","BA-006","BA-007"]:
    decide(fid, "incorporated", "PD1/PD2/PD3 operational definitions, scope handling, comparability rules, reporting protocol and benchmark source-of-record adopted for V2/PACK.", prop)

# ER findings
decide("ER-001", "incorporated", "Integrity verification adopted as import gate.", "")
decide("ER-002", "conflict_resolved",
       "Digest registration reconciled by MAIN: on-disk content authoritative; actual sha256 digests re-registered in research/ER002_digest_reconciliation.json; content unmodified.", "")
for fid in ["ER-003","ER-004","ER-005","ER-006","ER-007","ER-008","ER-009","ER-010"]:
    decide(fid, "incorporated", "Reviewer verification results and digest baseline adopted for downstream checks.", "")
print("decides done")
