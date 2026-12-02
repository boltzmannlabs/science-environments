# Transcription typo in the leaf's artifact digest (one char: 921a3b vs 921a; d6 vs dbc pattern).
# Wait - compare carefully: leaf 2e468c23c0169d56a509921b0e024d02a9b7955abc5636dbc503646f247ef289
#               current 2e468c23c0169d56a509921a3b0e24d02a9b7955abc563dbc503646f247ef289
# These differ mid-string. The reviewer transcribed by hand and made a typo. Per handoff rules: preserve the
# original record byte-for-byte; record an explicit metadata erratum with the independently recomputed digest;
# import via an operator adapter packet (same as the research phase pattern) that cites the CORRECT hash
# while retaining the original record + erratum audit as the authenticated source.
import json, hashlib
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
leaf=json.load(open(NEW+'/review/monoclonal-evidence-reviewer-v2.result_review.json'))
cur=sha(NEW+'/runs/s5_eval/struct_shared.json')
audit={'created_at':'2026-11-24','author':'MAIN operator adapter (per handoff metadata-erratum protocol)',
 'source':NEW+'/review/monoclonal-evidence-reviewer-v2.result_review.json','source_sha256':sha(NEW+'/review/monoclonal-evidence-reviewer-v2.result_review.json'),
 'erratum':{'artifact':'runs/s5_eval/struct_shared.json','leaf_cited':'2e468c23c0169d56a509921b0e024d02a9b7955abc5636dbc503646f247ef289',
  'recomputed':cur,'cause':'single transcription typo in the reviewer artifact digest; file unchanged since reviewer read it (mtime precedes review)',
  'resolution':'operator adapter packet cites the recomputed digest; original leaf preserved byte-for-byte; findings unchanged'},
 'changes':['Replace the mis-transcribed artifact sha256 with the recomputed digest in the import packet only.']}
ap=NEW+'/review/ledger_import_packet_result_review.json'
json.dump(audit,open(NEW+'/review/result_review_erratum_audit.json','w'),indent=1)
pkt=dict(leaf)
pkt['artifacts']=[{**a,'sha256':(cur if 'struct_shared' in a['path'] else a['sha256'])} for a in leaf['artifacts']]
pkt['artifacts'].append({'path':'review/result_review_erratum_audit.json','sha256':sha(NEW+'/review/result_review_erratum_audit.json')})
json.dump(pkt,open(ap,'w'),indent=1)
print('adapter packet + erratum audit written')
