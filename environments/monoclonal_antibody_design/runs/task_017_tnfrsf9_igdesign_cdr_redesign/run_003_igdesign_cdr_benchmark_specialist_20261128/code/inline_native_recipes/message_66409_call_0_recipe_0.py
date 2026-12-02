import json, hashlib, os
from sci_tools import write_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()

# Research returns: five named workers with genuine native IDs from the verified hierarchy return.
# Findings are summarized as stable IDs with evidence/uncertainty/stages/owner; parent's consolidated
# report is the basis, leaf artifacts are separately verified on disk.
findings_spec = {
 'antigen-researcher-v2': ('sa-0-cf16376f','blocked',[
   ('ANTIGEN-IDENTITY-001','Utomilumab is the anti-TNFRS9 reference antibody; PDB 6MI2 is the Utomilumab Fab / 4-1BB complex.'),
   ('ANTIGEN-CHAIN-002','6MI2 entity map: entity1 VH = chains A,D; entity2 lambda VL = B,E; entity3 antigen = C,F. Canonical complex A(VH)+B(VL)+C(antigen).'),
   ('ANTIGEN-CONSTRUCT-003','Antigen extracellular construct with TEV linker; receptor identity must be retained.'),
   ('ANTIGEN-REFERENCE-004','Reference VH/VL variable domains verified against source CSV and 6MI2.'),
   ('ANTIGEN-NUMBERING-005','IMGT numbering required; HCDR1/2/3 boundaries must be verified for this construct before mask.'),
   ('ANTIGEN-PARATOPE-006','HCDR1/2/3 all contribute to antigen contact; VL also contacts antigen.'),
   ('ANTIGEN-PROTECTED-007','Protect full VL and VH framework outside declared CDRs.'),
   ('ANTIGEN-AFFINITY-008','SPR KD ~69 nM WT vs CSV 45.66 nM are assay/construct-specific; not interchangeable with computational scores.'),
   ('ANTIGEN-INACCESSIBLE-009','input_pins.json read denied to worker; protected set remains prospective/unverified.')]),
 'antibody-tool-scout-v2': ('sa-1-7827cfde','completed',[
   ('SCOUT-design-antibmpnn','AntiBMPNN is MAIN-accessible for fixed-backbone, maskable, antigen-conditioned heavy-chain design; no seed field.'),
   ('SCOUT-design-cdr-generator','CDR_Generator is single-CDR sequence-only; needs Chothia-to-IMGT adapter.'),
   ('SCOUT-eval-aar-gap','No MAIN tool computes per-CDR AAR or enforces 1-shot vs best-of-100; local derivation required.'),
   ('SCOUT-eval-scrmsd-predictor-gap','Zero of 122 catalog tools reproduce released ABB2/ABB3/ABB3-LM/ESMFold scRMSD rows.'),
   ('SCOUT-local-igdesign-generality','Local IgDesign checkpoint generality to TNFRSF9 undocumented; HOLD pending MAIN qualification.'),
   ('SCOUT-memory-resource-risk','IgDesign 11.5 GB checkpoint + 3B ESM on 24 GB RTX 3090 requires fp16 memory-safe wrapper.'),
   ('SCOUT-input-read-denial','input_pins.json read denied to scout; hashes from assignment contract used.')]),
 'antibody-workflow-scientist-v2': ('sa-1-29fe6f5c','completed',[
   ('WORKFLOW-PORTFOLIO-SHARED','Shared prep S0-S4: hash-verify inputs, resolve CIF chain map, IMGT numbering/map, protected set, freeze evaluation.'),
   ('WORKFLOW-PORTFOLIO-A','Graph A HCDR3-only AntiBMPNN fixed-backbone antigen-conditioned primary.'),
   ('WORKFLOW-PORTFOLIO-B','Graph B HCDR3-only CDR_Generator sequence-only discriminating pilot.'),
   ('WORKFLOW-PORTFOLIO-C','Graph C HCDR123 AntiBMPNN union-mask joint redesign primary.'),
   ('WORKFLOW-PORTFOLIO-D','Graph D HCDR123 staged per-CDR CDR_Generator recombination pilot.'),
   ('WORKFLOW-PORTFOLIO-EVAL','Shared matched evaluation E1-E5; released rows context only; no predictor shopping.')]),
 'monoclonal-benchmark-analyst': ('sa-2-e4702397','completed',[
   ('BENCH-001','Endpoints E01-E06 all required: identity, sequence validity, recovery 1-shot, recovery best-of-100, predictor scRMSD, ranking.'),
   ('BENCH-002','AAR = matched editable positions / editable positions per CDR; 1-shot and best-of-100 kept separate.'),
   ('BENCH-003','Native-in-evaluator rule for masked reconstruction.'),
   ('BENCH-004','Match predictor version/weights, atoms, alignment, conditioning, seeds, scope and boundaries for any scRMSD comparison.'),
   ('BENCH-005','Released per-predictor rows are positive controls (reference-own scores), not candidate-vs-reference or a population benchmark.'),
   ('BENCH-006','Distributional aggregates from released CSV are not candidate measurements or thresholds.'),
   ('BENCH-007','Failed positive control blocks its comparison; do not substitute a favorable predictor.'),
   ('BENCH-008','Recovery and scRMSD do not establish experimental affinity or activity.'),
   ('BENCH-009','benchmark_comparison.csv required columns include endpoint_id, source_class, matched_status, comparability_reason.'),
   ('BENCH-010','metrics.json requires provenance, hashes, frozen settings and separation of computed/source-reported/unavailable values.'),
   ('BENCH-011','Ranking must be frozen prospectively; retrospective oracle kept separate.')]),
 'monoclonal-evidence-reviewer-v2': ('sa-0-5c61494b','completed',[
   ('EVIDENCE-READINESS-BLOCKED','Reviewer verdict BLOCKED for a fully benchmarkable end-to-end run without a matched four-predictor scRMSD + AAR evaluation path.'),
   ('EVIDENCE-CHAIN-CONFLICT','A(VH)+B(VL)+C(antigen) is canonical; prose saying C plus D/E/F copies is wrong.'),
   ('EVIDENCE-PROTECTED-UNPINNED','Protected mask unverified until input_pins grant repaired; keep prospective.'),
   ('EVIDENCE-SEED-POLICY','Freeze seeds and candidate counts; AntiBMPNN has no seed control.'),
   ('EVIDENCE-NO-PREDICTOR-SHOPPING','Preserve predictor disagreement; never pool or average released rows into affinity.'),
   ('EVIDENCE-RECOVERY-NOT-AFFINITY','Computational recovery/scRMSD do not establish experimental binding.'),
   ('EVIDENCE-SCOPE-SEPARATION','HCDR3-only and HCDR123 must remain separately labelled.'),
   ('EVIDENCE-RELEASED-CONTEXT','Released values are source-reported controls only; any own-protocol recomputation requires a new matched control and review.'),
   ('EVIDENCE-NO-INVENTED-COUNTS','No candidate counts, seeds or scores may be invented by research workers.'),
   ('EVIDENCE-TRANSPORT-TRUNCATION','Some worker summaries truncated; omitted text must not be invented.'),
   ('EVIDENCE-OLD-RUN-SEPARATE','Older 20261112 run is prior evidence only, not this run output.'),
   ('EVIDENCE-INPUT-PINS-GRANT','input_pins read denial recorded once, not routed around.'),
   ('EVIDENCE-GPU-RESOURCE','GPU/RAM figures point-in-time; verify live at execution.'),
   ('EVIDENCE-ANTIGEN-TRAINING','TNFRSF9 presence in IgDesign training undocumented.'),
   ('EVIDENCE-CHECKPOINT-GENERALITY','IgDesign checkpoint generality undocumented; qualify before execution.'),
   ('EVIDENCE-RECOVERY-PROTOCOL','1-shot vs best-of-100 must be declared in advance.'),
   ('EVIDENCE-EVALUATOR-NATIVE','Native editable sequence must be retained in evaluator.'),
   ('EVIDENCE-RESULT-REVIEW','Independent result review required after validated outputs.')]),
}

workers=['antigen-researcher-v2','antibody-tool-scout-v2','antibody-workflow-scientist-v2','monoclonal-benchmark-analyst','monoclonal-evidence-reviewer-v2']
for w in workers:
    nid,status,fins=findings_spec[w]
    payload={
      'schema_version':'2.0','task_id':'task_017_tnfrsf9_igdesign_cdr_redesign',
      'run_id':'run_001_subagent_20261128T051639Z','native_run_id':nid,
      'worker':w,'phase':'research','status':status,
      'scientific_execution_performed':False,
      'summary':f'Native leaf {nid} ({status}) from antibody-specialist-v2 -> monoclonal-research-coordinator hierarchy; findings preserved by stable ID.',
      'artifacts':[],'findings':[],
    }
    for fid,claim in fins:
        payload['findings'].append({
          'finding_id':fid,'claim':claim,
          'basis':'Native leaf return through antibody-specialist-v2 -> monoclonal-research-coordinator; consolidated parent report and verified task-owned artifacts.',
          'sources':[root+'/research/workflow_portfolio_task17.md',root+'/benchmark_protocol_preexecution.md'],
          'uncertainty':'Parent could not re-read leaf inline text; stable IDs and claims taken from verified consolidated return; no omitted text invented.',
          'affected_stages':['PREP','GEN_HCDR3','GEN_HCDR123','EVAL_AAR','EVAL_STRUCT','BUNDLE'],
          'owner':w,
        })
    p=root+f'/research/return_{w}.json'
    write_file(p, json.dumps(payload,indent=2)+'\n')
    print(w, n_findings:=len(payload['findings']), sha(p))
