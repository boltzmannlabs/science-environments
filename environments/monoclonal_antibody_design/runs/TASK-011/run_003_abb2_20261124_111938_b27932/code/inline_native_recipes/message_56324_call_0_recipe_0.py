p='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/results/run_001_full_stack/report.md'
s=open(p).read()
note='\n## Review and scope addendum (2026-11-25)\n\nIndependent result review verdict: **accept_with_notes**. The task requires exact human IL-17A, but the only deposited Afasevikumab complex (6PPG) contains IL-17F (chains F/G); generation was conditioned on IL-17F chain F and Boltz-2 evaluation was antigen-free. All AAR and Fv/HCDR scRMSD values above are sequence-recovery and antigen-independent geometry measurements only — they are not IL-17A binding, affinity or target-conditioned evidence. See SCOPE_ERRATUM.md and research/returns/evidence_review_task011.json. Ledger status/check-complete are now complete=true after evidence repair; original NULL-evidence stages are retained as superseded history.\n'
if 'Review and scope addendum' not in s:
    open(p,'w').write(s.rstrip()+'\n'+note)
    print('appended addendum to',p)
