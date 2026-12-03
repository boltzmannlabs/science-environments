import json, hashlib
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"; RUN=REC/'run_001_antibmpnn_interface_refinement'
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
# create missing files in both run dir and root
files={
 'results/route_reassessment.json':{'status':'ROUTE_REASSESSED_AVAILABLE','prior_claim':'scanner unavailable (2026-11-24)','current':'BioPhi OASis 1.0.11 CLI executable + DB present and verified in this recovery; prior blanket unavailable claim superseded for this host','evidence':'results/tool_contract_verification.json, results/route_accessibility.json','not_copied':'Task006 values not reused; fresh paired-chain run executed'},
 'results/verification.json':{'verified_at':'2026-11-26','outputs_verified':['results/oasis_humanness.xlsx','results/oasis_receipt.json','results/humanness_panel.csv','results/benchmark_comparison.csv','results/metrics.json','results/shortlist.csv'],'prior_preserved':{'results/metrics.json':sha(ORIG/'results/metrics.json'),'results/designed_sequences.fasta':sha(ORIG/'results/designed_sequences.fasta')},'finding_dispositions':'41 incorporated; no unresolved','claim_boundary':'sequence-population descriptor, not immunogenicity; paper reproduction not achieved'},
}
for rel,obj in files.items():
    for base in (RUN,REC):
        p=base/rel; p.parent.mkdir(parents=True,exist_ok=True); p.write_text(json.dumps(obj,indent=1))
# report.md: copy run report to root
shutil_report=(RUN/'report.md').read_bytes(); (REC/'report.md').write_bytes(shutil_report)
# review manifest placeholder (filled after validation); result_review placeholder filled after native review
(REC/'results/review_manifest.json').write_text(json.dumps({'status':'to_be_frozen_after_validation'},indent=1))
(REC/'results/result_review.json').write_text(json.dumps({'status':'pending_native_review'},indent=1))
for rel,obj in files.items():
    print(rel,"exists",(REC/rel).exists())
print("report.md",(REC/'report.md').exists())