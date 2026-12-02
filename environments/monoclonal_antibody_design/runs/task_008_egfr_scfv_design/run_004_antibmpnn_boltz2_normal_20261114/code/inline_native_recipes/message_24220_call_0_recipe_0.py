import json, time
now=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())
ID='6afb04eb9850a93adf684c8f'

# ---- 1) report.md wording corrections ----
p='results/task_008_egfr_scfv_design/run_002/report.md'
t=open(p).read()
t=t.replace('''With complete conditioning the original gates still yield a genuine bounded negative result:
framework CA RMSD 0.52-2.59 A (3/4 pass <2.0), but true-peptide-bond connectivity fails inside
the designed CDRs in all 4 samples (12-23 out-of-range CA-CA per sample, up to 10.9 A;
framework outside the CDRs intact; CDR-antigen clashes 0.75-2.29 A). 0/4 candidates accepted;
AntiBMPNN sequencing and Boltz2 evaluation were NOT executed. The designed-CDR geometry defect
is systematic (8 seeds across v1/v2, same family as the agcdr_diff voids). Remote doc
6afb04eb9850a93adf684c8f remains the primary source, outcome unknown.''',
'''With complete conditioning the structural-QC outcome is a genuine bounded negative result:
framework CA RMSD 0.52-2.59 A (3/4 within the diagnostic 2.0 A cutoff), but true-peptide-bond
connectivity fails inside the designed CDRs in all 4 eligible v2 samples (12-23 out-of-range
CA-CA per sample, up to 10.9 A; framework outside the CDRs intact; CDR-antigen clashes
0.75-2.29 A). 0 of 4 eligible v2 samples accepted; AntiBMPNN sequencing and Boltz2 evaluation
were NOT executed (downstream non-execution is recorded, not relabeled).

Seed/provenance note (corrected): v1 and v2 each used seeds 2026/2027/2028/2029, so the local
evidence base is 4 unique seeds over 8 raw structures across two preprocessing versions — not
8 distinct seeds. The 4 v1 outputs remain excluded partial-context preprocessing deviations
and are not blended into the eligible yield; the intended complete-conditioning result is
0 accepted / 4 eligible. (A raw-attempt count of 8 is used only where explicitly labeled.)

Cause calibration: the observed local generator pipeline under the recorded shipped
configuration (configs/inference.json: n_cycle=1, n_inference_steps=1; checkpoint coverage
verified 100% by independent audit) produced unacceptable CDR geometry. The exact internal
cause — trained model vs adapter/export/configuration — is NOT proven by geometry alone; no
trained-model defect or necessary tool-version replacement is asserted.

Threshold provenance: the predeclared G6 criterion (LOCAL_EXECUTION_PLAN.md v1.0, 2026-11-16
21:04Z, before any local execution) requires framework integrity + CDR geometry verification
against the agcdr_diff void pattern (framework RMSD 15-28 A). The numeric cutoffs used in the
validation scripts (framework CA RMSD < 2.0 A; consecutive CA-CA 2.5-5.0 A) are a diagnostic
implementation of that structural-QC criterion, chosen at validation time, not historical
pre-execution thresholds.

Remote doc '''+ID+''' remains the primary source, outcome unknown.''')
open(p,'w').write(t)
print('report.md corrected')

# ---- 2) run.json ----
p='results/task_008_egfr_scfv_design/run_002/run.json'
d=json.load(open(p))
for st in d['stages']:
    if st.get('local_execution'):
        st['local_execution']['note']=('genuine bounded negative result with complete conditioning (independently audited: '
            '4/4 binding, 100% checkpoint coverage); 0 accepted / 4 eligible v2 samples; v1 = 4 excluded partial-context deviations '
            '(seeds 2026-2029 reused by v2; 4 unique seeds over 8 raw structures, never counted as 8 distinct seeds); '
            'cause calibrated to recorded configuration (n_cycle=1, n_inference_steps=1) — internal cause not proven; '
            'no retry under unchanged configuration')
        st['local_execution']['configuration_scope']={'config':'configs/inference.json (shipped)','n_cycle':1,'n_inference_steps':1,
            'checkpoint_coverage_audit':'task8_local_epitope_v2_output_audit.json: 1.0'}
d['outcome']['next_action']=('Remote doc '+ID+' remains primary; reader2 polls (404=unknown). If it delivers, apply the SAME '
    'structural-QC criterion (G6) before any downstream stage. Local lane closed under the recorded shipped configuration '
    '(n_cycle=1, n_inference_steps=1); asserting a model defect or requiring a tool-version change would need deeper evidence '
    'than geometry alone.')
json.dump(d,open(p,'w'),indent=2)
print('run.json corrected')

# ---- 3) tool_details C04 ----
p='src/task_008_egfr_scfv_design/run_002/inputs/execution_records/tool_details.json'
td=json.load(open(p))
c=td['C04']
c['outcome']=('genuine bounded negative result after complete input conditioning (independently audited 4/4 binding, '
    'checkpoint coverage 1.0): designed-CDR geometry fails structural QC in 4/4 eligible v2 samples; downstream not executed; '
    'cause attributed to the recorded shipped configuration (n_cycle=1, n_inference_steps=1), internal cause not proven')
c['statistics']={'eligible_v2_samples':4,'accepted':0,'v1_role':'4 excluded partial-context preprocessing deviations (preserved)',
    'seeds':'v1 and v2 both 2026/2027/2028/2029 -> 4 unique seeds over 8 raw structures; never reported as 8 distinct seeds'}
c['configuration_scope']={'config':'/home/boltzmann10/agent_sci_boltpro_errors_tools/epitope_abgen/configs/inference.json','n_cycle':1,'n_inference_steps':1}
c['gate_provenance']=('G6 predeclared (LOCAL_EXECUTION_PLAN.md v1.0, pre-execution): framework integrity + CDR geometry vs agcdr '
    'void pattern (15-28 A). Numeric cutoffs (fw CA RMSD<2.0 A; CA-CA 2.5-5.0 A) = diagnostic implementation chosen at '
    'validation time, not historical thresholds.')
c['validation']['accepted']='0 of 4 eligible v2 samples'
json.dump(td,open(p,'w'),indent=2)
print('tool_details corrected')

# ---- 4) comparison.md (fix silently-failed replace) ----
p='benchmark/monoclonal_antibody_design/task_008_egfr_scfv_design/comparison.md'
t=open(p).read()
old="""- run_002 (Boltzmann lane, waiting_remote): no comparable output — remote epitope_abgen
  6afb04eb9850a93adf684c8f still pending; a same-method local replica (identical inputs and
  parameters) completed 2026-11-16 but 0/4 samples passed the predeclared geometry gates
  (CDR-internal chain breaks), so zero candidates entered evaluation; evidence archived in
  its run.json/report.md."""
new="""- run_002 (Boltzmann lane, waiting_remote): no comparable output — remote epitope_abgen
  6afb04eb9850a93adf684c8f still unresolved (404 = outcome_unknown). A same-method local
  replica with complete input conditioning (all 226 antibody residues + 25/25 epitope +
  exact mask, independently audited) completed 2026-11-16: 0 of 4 eligible samples passed
  structural QC (CDR-internal chain breaks up to 10.9 A; framework intact outside CDRs), so
  zero candidates entered evaluation. Four additional v1 structures are preserved as
  excluded partial-context preprocessing deviations and are not blended into the eligible
  yield. Cause is attributed to the recorded shipped configuration (n_cycle=1,
  n_inference_steps=1); no model defect is asserted. Evidence: run.json/report.md."""
assert old in t, 'comparison old block not found'
t=t.replace(old,new)
open(p,'w').write(t)
print('comparison.md corrected')

# ---- 5) execution_summary.md append ----
p='src/task_008_egfr_scfv_design/run_002/logs/execution_summary.md'
t=open(p).read()
t=t.replace('''## Final state
waiting_remote — epitope_abgen 6afb04eb9850a93adf684c8f pending; poller monitored.''',
'''## Local same-method replicas (2026-11-16, remote still unresolved)
- v1 (partial context): generator 512->416 token crop dropped 33 antibody framework residues
  from model tokens; 4 outputs preserved as excluded preprocessing deviations.
- v2 (input-preparation correction, max_feature_tokens=416): complete conditioning asserted
  BEFORE and AFTER generation (226 Ab + 25/25 epitope + exact mask; independently audited
  4/4 binding, checkpoint coverage 1.0). Structural QC: 0 of 4 eligible samples accepted
  (CDR-internal chain breaks up to 10.9 A; framework intact outside CDRs). Downstream
  AntiBMPNN/Boltz2 NOT executed. Seeds 2026-2029 in both v1 and v2 = 4 unique seeds over
  8 raw structures. Cause attributed to the recorded shipped configuration (n_cycle=1,
  n_inference_steps=1); internal cause not proven.

## Final state
waiting_remote — epitope_abgen 6afb04eb9850a93adf684c8f pending; poller monitored.
Local lane closed under the recorded configuration (negative result archived).''')
open(p,'w').write(t)
print('execution_summary.md updated')

# ---- 6) observable event ----
ev={'utc':now,'event':'statistical/provenance wording corrections after v2 (no new inference)',
    'note':('Corrected: (1) seeds — v1 and v2 both 2026/2027/2028/2029, i.e. 4 unique seeds over 8 raw structures, not 8 '
            'distinct; eligible denominator = 4 v2 samples (0 accepted); 4 v1 outputs = excluded partial-context deviations, '
            'raw count 8 only when labeled. (2) cause — attributed to the observed local generator pipeline under the recorded '
            'shipped configuration (n_cycle=1, n_inference_steps=1); trained-model vs adapter/export/configuration NOT '
            'distinguished. (3) threshold provenance — G6 criterion predeclared in LOCAL_EXECUTION_PLAN.md v1.0 (pre-execution); '
            'numeric cutoffs (fw RMSD<2.0 A, CA-CA 2.5-5.0 A) labeled diagnostic implementation. (4) canonical remote ID '
            '6afb04eb9850a93adf684c8f confirmed; duplicated-substring typo existed only in a chat closeout, never in files.')}
with open('src/task_008_egfr_scfv_design/run_002/inputs/execution_records/observable_events.jsonl','a') as f:
    f.write(json.dumps(ev)+'\n')
print('event recorded')
