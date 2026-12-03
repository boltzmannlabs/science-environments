import json, hashlib
from pathlib import Path
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
ev={'artifacts':[
   {'path':'execution/S02R2/out/designed_scfv.fasta','sha256':sha('execution/S02R2/out/designed_scfv.fasta')},
   {'path':'execution/S02R2/out/extraction_manifest.json','sha256':sha('execution/S02R2/out/extraction_manifest.json')}],
 'outcome':'success',
 'summary':'16 candidates re-assembled parent-faithful: all positions outside the frozen study CDR windows restored to the authoritative parent (35 restorations logged with lineage: K107 x16, VL33 x16, VL56 x3); DiffAb raw outputs unchanged; 16/16 unique scFv sequences.',
 'endpoints':[]}
json.dump(ev,open('execution/S02R2/evidence.json','w'),indent=1)
ev3={'artifacts':[
   {'path':'execution/S03/integrity_report.json','sha256':sha('execution/S03/integrity_report.json')},
   {'path':'execution/S03/integrity_gate_v2.py','sha256':sha('execution/S03/integrity_gate_v2.py')},
   {'path':'execution/S03/integrity_report_v1_FAILED.json','sha256':sha('execution/S03/integrity_report_v1_FAILED.json')}],
 'outcome':'success',
 'summary':'E1 hard gates enforced on the 16 parent-faithful candidates: zero framework edits outside H1 26-33/H2 51-58/H3 97-109/L1 27-32/L2 50-55/L3 89-97; linker byte-exact; VH(120)-linker-VL(107) order; CDR length vector [8,8,13,6,6,9] all pass. Liability scan (reporting-only): 9 asp-isomerization motifs, 4 N-glyco sequons, 13 Met/Trp oxidation candidates across CDRs. First-run failure (0/16, Chothia-convention edits at VL33/56) retained as integrity_report_v1_FAILED.json.',
 'endpoints':[{'id':'E1','status':'computed','value':0,'definition':{'metric':'framework_edit_count_outside_declared_CDR_boundaries','unit':'count','scope':'VH 1-120 + VL 1-107 chain-local; CDR windows H1 26-33,H2 51-58,H3 97-109,L1 27-32,L2 50-55,L3 89-97 (EV-003 pinned); linker AGGGGSGGGGSGGGS byte-exact; VH-first order','protocol':'local deterministic sequence diff vs parent scfv sha cbdb24aac3fe9b15b738816421fa02b422d341fde5ccd6ffb12a763763516a93; zero edits outside windows is the hard gate; CDR length vector [8,8,13,6,6,9]'},'control_id':'parent_control','evidence_path':'execution/S03/integrity_report.json'}]}
json.dump(ev3,open('execution/S03/evidence.json','w'),indent=1)
print('evidence files written')
