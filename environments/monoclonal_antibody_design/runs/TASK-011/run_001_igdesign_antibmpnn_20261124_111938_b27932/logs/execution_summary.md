# Execution summary (task_011 run_001_full_stack)

Preparation: Afasevikumab VH/VL verified as exact prefixes of 6PPG chains H/L; IL-17FF antigen chain F selected by contact evidence; complex prepared and hashed.

Tools: IgDesign rev 70431eef (local, fp16 hardware adaptation, exclusive GPU lock held per stage); Boltzmann AntiBMPNN antibmpnn_020 (2 remote jobs); Boltz-2 (13 valid remote jobs, 4 excluded attempts documented).

Outputs: 202 IgDesign samples, 80 AntiBMPNN sequences, 13 evaluated Fv models, 41 benchmark-comparison rows, full deliverable bundle under results/task_011_il17a_igdesign_cdr_redesign/run_001_full_stack/.

Key numbers: HCDR3-only AAR 0.5000 (1-shot) / 0.6875 (best-of-100); HCDR123 AAR 1-shot 0.75/0.75/0.4375, best-of-100 0.875/1.000/0.6875; Boltz2 Fv scRMSD native control 0.6316 A, candidates 0.8161-1.4761 A.

Decisions: excluded corrupted/duplicate Boltz2 submissions before analysis; corrected Kabsch bug after native-control sanity failure; preserved executed generation outputs instead of duplicating GPU work under RAM pressure; recorded scheduler and specialist-dispatch blockers precisely.
