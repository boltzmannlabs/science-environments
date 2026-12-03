import json
from pathlib import Path
r={'jobs':[
 {'cell':'hcdr3_antibmpnn_1shot','job_name':'AntiBMPNN','doc_id':'6b05b6586a16f64f7a9425e5','experiment_name':'AntiBMPNN - 20261124-160750Z - a9fd80','submitted_utc':'2026-11-24T16:07:50Z','generation_count':1,'mask':'96-103'},
 {'cell':'hcdr3_antibmpnn_100','job_name':'AntiBMPNN','doc_id':'6b05b668b5e9e7e2abe1d52d','experiment_name':'AntiBMPNN - 20261124-160806Z - 8f2153','submitted_utc':'2026-11-24T16:08:06Z','generation_count':100,'mask':'96-103'},
 {'cell':'hcdr123_antibmpnn_1shot','job_name':'AntiBMPNN','doc_id':'6b05b67a1715676d034060ae','experiment_name':'AntiBMPNN - 20261124-160823Z - f9eea6','submitted_utc':'2026-11-24T16:08:23Z','generation_count':1,'mask':'25-32,50-57,96-103'},
 {'cell':'hcdr123_antibmpnn_100','job_name':'AntiBMPNN','doc_id':'6b05b68f6a16f64f7a942605','experiment_name':'AntiBMPNN - 20261124-160845Z - ed8ff9','submitted_utc':'2026-11-24T16:08:45Z','generation_count':100,'mask':'25-32,50-57,96-103'}],
 'input':{'path':'users/680f678c1b1d883c92aa706c/1795536270832/5ngv.pdb','sha256':'c3ad6c80916e99679a8db17b7a15b26278af7eafa316b70a044360b1899dfa67'},
 'encoding':'SN2-frozen 1-based chain-seq-index','backend_fixed':{'seed':37,'temp':0.1}}
Path('run-artifacts/antibmpnn_submissions.json').write_text(json.dumps(r,indent=1))
print('recorded 4 jobs')
