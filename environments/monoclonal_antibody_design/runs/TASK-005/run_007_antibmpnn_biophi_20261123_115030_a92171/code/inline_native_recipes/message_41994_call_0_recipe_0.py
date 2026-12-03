import json, hashlib, os
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
ENV = Path("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design")
FRESH = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/task_005_gal3bp_glycan_aware_interface_refinement")
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()

REF = ENV/"src/task_005_gal3bp_glycan_aware_interface_refinement/run_001_antibmpnn_interface_refinement/inputs/gal3bp_w1_ref_complex/ref_rank1_clean.pdb"
FASTA = ENV/"src/task_005_gal3bp_glycan_aware_interface_refinement/run_001_antibmpnn_interface_refinement/inputs/gal3bp_w1_ref_complex/bdbv43_vhvl.fasta"
AFM = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/task_005_gal3bp_glycan_aware_interface_refinement/s0_complex/AF_Q08380_F1_model_v6.pdb")
LIB_QC = FRESH/"generation/wf1_antibmpnn/candidates_qc.csv"
LIB_FA = FRESH/"generation/wf1_antibmpnn/raw/antibmpnn_artifacts/model_output/seqs"
LIB_RUN = FRESH/"generation/wf1_antibmpnn/raw/run_manifest.json"
PY = "/home/boltzmann10/anaconda3/bin/python"

E1_DEF = {"metric": "E1-scoped interface metrics", "region": "antigen chain C mature T202 F209 D236 S238 F239 M241 P242 Y246 Q274-V281 (FL +18)", "protocol": "frozen counting string per artifact; identical across arms"}
def ep(id_, metric, region, protocol, control="CTRL-REF", required=True):
    return {"id": id_, "required": required, "definition": {"metric": metric, "region": region, "protocol": protocol}, "control_id": control}

endpoints = [
 ep("EP-ACC-01","E1 protein-only SASA (A^2)","antigen chain C, 16 E1 residues (mature 202-281)","freesasa 2.2.1-class probe 1.4 A, default classifier, on the arm's built complex protein-only"),
 ep("EP-ACC-02","Glycan-associated dSASA at E1 (proxy, A^2)","antigen chain C, 16 E1 residues","dSASA = SASA_E1(protein-only) - SASA_E1(protein+glycan conformer); Man5GlcNAc2-scale static conformers at 7 glycosite ND2; site-wise independent; per-conformer rows + per-site mean/sd; never compared numerically to paper 2.9 A^2"),
 ep("EP-ACC-03","Global glycan-associated SASA reduction (proxy, A^2)","whole antigen chain C","same convention as EP-ACC-02, per-site rows; never compared numerically to paper ~1299 A^2"),
 ep("EP-ACC-04","Glycan-antibody clash count","frozen glycan conformers vs Fv chains A/B heavy atoms","severe <2 A count (required readout 0) + soft 2-3.5 A count, same conformer set all arms"),
 ep("EP-ACC-05","Severe inter-molecular clash gate","Fv(A,B) vs antigen(C) heavy atoms","pairs <2 A on built complex; pass = 0; same build protocol all arms"),
 ep("EP-STB-01","Interface RMSD per independent sample (A)","interface heavy atoms = Fv/antigen heavy atoms within 5.0 A in start model; Kabsch on antigen CA","OpenMM GBn2 300 K, dt 2 fs HMR, 0.5 ns equil + 1.0 ns production, 60 snapshots, seeds 1/2/3; per-snapshot iRMSD vs start model; per-replica mean/sd/max; <3 replicas = incomplete"),
 ep("EP-STB-02","5 A boundary outcome per replica (in-house label)","as EP-STB-01","per-replica boolean max iRMSD <= 5 A over production snapshots + count of snapshots >5 A; protocol-incomparable to paper heated hMD"),
 ep("EP-STB-03","Contact persistence","static <=5.0 A Fv-antigen heavy-atom contacts of start model","fraction of production snapshots retaining each contact; persistence mean + count >50%; per-contact arrays retained"),
 ep("EP-STB-04","Predictor inter-model interface RMSD spread (model agreement, NOT stability)","interface heavy atoms of rank-1 model","pairwise interface RMSD across >=5 AFM models of the same arm, Kabsch on antigen CA","CTRL-REF",required=False),
 ep("EP-INT-01","Inter-molecular heavy-atom contacts <=5.0 A (count, no direction)","Fv(A,B) vs antigen(C)","local geometric counter (Bio.PDB NeighborSearch class), full side chains rebuilt identically for all arms; counting string per row"),
 ep("EP-INT-02","Hydrogen bonds","Fv vs antigen","donor-acceptor <=3.5 A, angle >=120 deg; count + pair list"),
 ep("EP-INT-03","H-bond share (in-house denominator)","Fv vs antigen","H-bonds / heavy-atom contacts <=5 A; qualitative-only vs paper ~67% (unique-interaction denominator)"),
 ep("EP-INT-04","Salt bridges","Fv vs antigen","charged acid-base atom pair <=4.0 A; count + antigen-directed count; full side chains required"),
 ep("EP-INT-05","Predicted binding energy dG (kcal/mol)","arm's built complex","Prodigy (local CLI, version recorded), identical structure set as EP-INT-01"),
 ep("EP-INT-06","Interface confidence ipTM/pAE (unitless, NOT affinity)","per-arm complex","Multimer_Structure_Prediction (AF2-M v3, 5 models), colon-joined VH:VL:antigen(mature 567); E1 retention verified (426/567 cap); off-E1 high-confidence modes flagged not pooled", required=True),
 ep("EP-SEQ-01","Framework edits (count, required 0)","VH/VL vs reference outside CDR masks VH 26-34,52-59,98-112; VL 27-32,50-52,89-97 (sequential local)","pairwise diff on built-complex sequences; nonzero = blocking violation"),
 ep("EP-SEQ-02","Reference-to-candidate mutation record","VH/VL CDR windows","per-position list + count vs reference"),
 ep("EP-SEQ-03","Germline V-gene identity %","VH and VL separately","ANARCI/anarcii IMGT scheme, same caller/dataset all arms"),
 ep("EP-SEQ-04","Humanness (OASis-class) ","VH/VL","BioPhi-class scanner if a working implementation exists; else labeled non-coverage (germline identity never substituted)", required=False),
 ep("EP-SEQ-05","Developability liabilities","VH/VL (+structures for exposure)","unpaired Cys; CDR NG/NS/NT deamidation; CDR NXS/T glycosylation motifs; Netsolp solubility (platform, prediction_type S) where submitted; heuristic labels"),
 ep("EP-SEQ-06","Stability-binding DDG (kcal/mol, optional)","per arm vs WT complex","stability-binding-ddg (display Stability-Binding DDG); sign convention verified on first output batch; all arms or none", required=False),
 ep("EP-CON-01","Conformational populations/persistence","as EP-STB-03","population fractions of retained contacts from MD snapshots; relative estimate only"),
 ep("EP-CON-02","Free-energy landscape (optional)","interface coordinates","GaMD-class; absent -> populations-only; never a binding free energy", required=False),
]

stages = []
def stage(id_, wf, op, tool, version, inputs, params, deps, outputs, eps, kind="local", command=None, res=None, seed=None):
    s = {"id": id_, "workflow": wf, "operation": op, "tool": tool, "version": version, "inputs": inputs, "parameters": params, "seed": seed, "depends_on": deps, "outputs": outputs, "required_endpoints": eps, "kind": kind}
    if command: s["command"] = command; s["cwd"] = "."
    if res: s["resources"] = res
    stages.append(s)

def inp(p): return {"path": str(p), "sha256": sha(p)}
def from_stage(st, p): return {"from_stage": st, "path": p}

WF = "wf-a-antibmpnn-fixed-backbone"
# P0 prep
stage("p0-intake", WF, "intake provenance freeze", "MAIN manual", "manual", [inp(REF), inp(FASTA), inp(LIB_QC), inp(LIB_RUN), inp(ENV/"tasks/monoclonal_antibody_design/task_005_gal3bp_glycan_aware_interface_refinement.md"), inp(ENV/"benchmark/monoclonal_antibody_design/task_005_gal3bp_glycan_aware_interface_refinement/reference.md")],
      {"note": "verify hashes; record versions; numbering map; control definitions"}, [], ["inputs/intake_manifest.json", "inputs/numbering_map.json", "inputs/controls.json"], [], "manual")
stage("ga-reuse-library", WF, "AntiBMPNN library adoption by scientific identity (job 6b001b888113790ff9a8b5d5, terminal Success)", "AntiBMPNN (platform, reused)", "antibmpnn_020 T-0.1 N-0.0",
      [from_stage("p0-intake", "inputs/numbering_map.json"), inp(LIB_QC), inp(LIB_RUN)] + [inp(p) for p in sorted(LIB_FA.glob("*.fa"))],
      {"provenance": "fresh_mab_campaign_20261120T071458Z WF1; identical input ref_rank1_clean.pdb sha 9c304752..., masks A:26-34,52-59,98-112; B:27-32,50-52,89-97, generation_count 40, 0 off-mask; no resubmission"},
      ["p0-intake"], ["inputs/candidate_library.fasta", "inputs/candidate_mutation_record.csv", "raw/ga_reuse_provenance.json"], ["EP-SEQ-02"], "local",
      command=[PY, "code/s01_adopt_library.py"], res={"cpu": 1, "ram_mb": 1024})
stage("p0-glycan", WF, "glycan conformer set freeze (Man5GlcNAc2 scale, mature numbering)", "freesasa + in-house conformer builder", "freesasa 2.2.1; s0_step5_glycan.py adapted",
      [from_stage("p0-intake", "inputs/numbering_map.json"), inp(REF), inp(Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/task_005_gal3bp_glycan_aware_interface_refinement/s0_complex/glycan_conformers.json"))],
      {"sites_mature": [51,107,174,344,380,533,562], "scale": "Man5GlcNAc2", "probe_A": 1.4, "convention": "dSASA = SASA_E1(protein-only) - SASA_E1(protein+conformer); site-wise independent; no cross-product", "e1_floor_wording": ">=16.9 A min heavy-atom (>=17.2 A to CA) from nearest glycosite ND2"},
      ["p0-intake"], ["inputs/glycan_convention.json", "inputs/glycan_conformers/"], ["EP-ACC-02", "EP-ACC-03"], "local", command=[PY, "code/s02_glycan_conformers.py"], res={"cpu": 2, "ram_mb": 2048})
stage("e-build-arms", WF, "build full-side-chain complexes for CTRL-REF, CTRL-MUT1, candidates (identical PDBFixer rebuild)", "PDBFixer + OpenMM minimization", "pdbfixer (base env) / openmm 8.5.2",
      [from_stage("p0-intake", "inputs/controls.json"), from_stage("ga-reuse-library", "inputs/candidate_library.fasta"), inp(REF)],
      {"protocol": "graft sequences onto reference backbone; PDBFixer addMissingAtoms for ALL residues (full side chains); amber14 GBn2 minimization 2000 steps; identical for all arms", "chains": "A=VH B=VL C=mature antigen"},
      ["p0-intake", "ga-reuse-library"], ["raw/arms/*.pdb", "raw/arms/build_manifest.json"], ["EP-ACC-05"], "local", command=[PY, "code/s03_build_arms.py"], res={"cpu": 2, "ram_mb": 4096})
stage("e-s1-control", WF, "CTRL-S1 fresh positive control prediction (unmodified BDBV-43 + mature Gal-3BP)", "Multimer_Structure_Prediction", "AF2-Multimer v3 platform",
      [inp(FASTA), inp(REF)], {"input": "colon-joined VH:VL:antigen(mature 1-567)", "models": 5, "pass_rule": "interface recovered (antibody placed on antigen with E1 or template-interface contacts present) and ipTM recorded; off-E1 high-confidence mode flagged"}, ["p0-intake"], ["raw/tc01/CTRL-REF/"], ["EP-INT-06"], "remote")
stage("e-tc01-predict", WF, "TC-01 ensemble complex prediction all arms", "Multimer_Structure_Prediction", "AF2-Multimer v3 platform",
      [from_stage("e-build-arms", "raw/arms/build_manifest.json"), from_stage("e-s1-control", "raw/tc01/CTRL-REF/")], {"models_per_arm": 5, "arms": "CTRL-MUT1 + every shortlisted candidate (CTRL-REF = e-s1-control)", "post": "E1 retention check; E1-scoped pLDDT; off-E1 mode flag; model-agreement iRMSD (EP-STB-04, optional)"},
      ["e-build-arms", "e-s1-control"], ["raw/tc01/<ARM>/"], ["EP-INT-06", "EP-STB-04"], "remote")
stage("e-tc02-chem", WF, "TC-02 interface chemistry + clash gate on built complexes", "local geometric counter (interface_chemistry convention)", "Bio.PDB NeighborSearch; frozen counting string",
      [from_stage("e-build-arms", "raw/arms/build_manifest.json"), from_stage("p0-intake", "inputs/numbering_map.json")],
      {"counting_string": "contacts: inter-molecular heavy-atom pairs <=5.0 A; H-bonds: donor-acceptor <=3.5 A angle >=120; salt bridges <=4.0 A charged pairs (antigen-directed subset); clashes: <2 A severe, 2-3.5 A soft; E1 subset = mature 202-281"},
      ["e-build-arms"], ["raw/tc02/<ARM>_chem.json", "raw/tc02/summary.csv"], ["EP-INT-01", "EP-INT-02", "EP-INT-03", "EP-INT-04", "EP-ACC-05"], "local", command=[PY, "code/s05_interface_chem.py"], res={"cpu": 2, "ram_mb": 4096})
stage("e-tc03-sasa", WF, "TC-03 SASA + frozen glycan proxy (EP-ACC-01..04)", "freesasa 2.2.1", "freesasa 2.2.1",
      [from_stage("e-build-arms", "raw/arms/build_manifest.json"), from_stage("p0-glycan", "inputs/glycan_convention.json")], {"probe_A": 1.4, "convention": "as inputs/glycan_convention.json"},
      ["e-build-arms", "p0-glycan"], ["raw/tc03/<ARM>_sasa.json", "raw/tc03/summary.csv"], ["EP-ACC-01", "EP-ACC-02", "EP-ACC-03", "EP-ACC-04"], "local", command=[PY, "code/s06_sasa_glycan.py"], res={"cpu": 1, "ram_mb": 2048})
stage("e-tc05-prodigy", WF, "TC-05 Prodigy predicted dG on identical structure set", "Prodigy (local CLI)", "prodigy CLI (anaconda base)",
      [from_stage("e-build-arms", "raw/arms/build_manifest.json")], {"chains": "all", "structures": "raw/arms/<ARM>.pdb (same set as TC-02)"},
      ["e-build-arms"], ["raw/tc05/<ARM>_prodigy.txt", "raw/tc05/summary.csv"], ["EP-INT-05"], "local", command=[PY, "code/s07_prodigy.py"], res={"cpu": 1, "ram_mb": 1024})
stage("e-tc10-qc", WF, "TC-10 structural QC: Mol_Probity (platform) measurement_only + local model-agreement matrices", "Mol_Probity + local Kabsch", "MolProbity platform + in-house",
      [from_stage("e-build-arms", "raw/arms/build_manifest.json"), from_stage("e-tc01-predict", "raw/tc01/<ARM>/")], {"execution_mode": "measurement_only", "irmsd_selection": "interface heavy atoms; Kabsch on antigen CA"}, ["e-build-arms", "e-tc01-predict"], ["raw/tc10/molprobity/<ARM>/", "raw/tc10/model_agreement.csv"], [], "remote")
stage("e-md-shortlist-gate", WF, "MD shortlist gate (frozen before outcome inspection)", "MAIN manual", "manual", [from_stage("ga-reuse-library", "inputs/candidate_library.fasta")],
      {"rule": "MD arms = CTRL-REF + CTRL-MUT1 + the 5 pre-selected library candidates (G3BP-F1-02/15/33/34/37; selection made in the prior campaign by a static composite, before any predictor output of this run). Arms failing EP-ACC-05 (severe clash >0) or EP-SEQ-01 (framework edit) are excluded and recorded."},
      ["ga-reuse-library"], ["inputs/md_shortlist.json"], [], "manual")
stage("e-tc04-md", WF, "TC-04 MD sampling: 3 seeds x (0.5+1.0 ns) per arm, bounded, shared GPU lock", "OpenMM (local)", "openmm 8.5.2 OpenCL single",
      [from_stage("e-build-arms", "raw/arms/build_manifest.json"), from_stage("e-md-shortlist-gate", "inputs/md_shortlist.json")],
      {"seeds": [1,2,3], "equil_ns": 0.5, "prod_ns": 1.0, "n_snapshots": 60, "dt_fs": 2.0, "temperature_K": 300, "solvent": "GBn2 implicit (amber14)", "precision": "OpenCL single", "nan_guard": "3x 2fs tries then 1fs fallback"},
      ["e-build-arms", "e-md-shortlist-gate"], ["raw/tc04/<ARM>_s<SEED>.npz"], ["EP-STB-01", "EP-STB-02", "EP-STB-03", "EP-CON-01"], "local",
      command=[PY, "code/s08_md.py"], res={"cpu": 2, "ram_mb": 4096, "gpu": True, "gpu_mb": 6000})
stage("e-md-analysis", WF, "per-snapshot iRMSD + contact persistence + boundary outcomes", "in-house analysis (run_001 md_analysis convention)", "frozen",
      [from_stage("e-tc04-md", "raw/tc04/<ARM>_s<SEED>.npz"), from_stage("e-build-arms", "raw/arms/build_manifest.json")], {"irmsd": "Kabsch on antigen CA; RMSD over interface heavy atoms vs start model", "persistence": "fraction of snapshots retaining each static <=5 A contact"},
      ["e-tc04-md"], ["raw/tc04/md_analysis.json", "raw/tc04/per_snapshot.csv"], ["EP-STB-01", "EP-STB-02", "EP-STB-03", "EP-CON-01"], "local", command=[PY, "code/s09_md_analysis.py"], res={"cpu": 1, "ram_mb": 2048})
stage("e-seq-quality", WF, "TC-06/07/08 sequence quality (numbering, mask assertion, germline, liabilities, humanness status)", "ANARCI/anarcii + local liability scanner + BioPhi (if usable)", "anarcii 2.0.8; in-house",
      [from_stage("e-build-arms", "raw/arms/build_manifest.json"), from_stage("p0-intake", "inputs/numbering_map.json")], {"scheme": "imgt", "masks": "VH 26-34,52-59,98-112; VL 27-32,50-52,89-97", "humanness": "attempt BioPhi-class; else labeled non-coverage"},
      ["e-build-arms"], ["raw/seqq/numbering.csv", "raw/seqq/liabilities.csv", "raw/seqq/seq_quality.json"], ["EP-SEQ-01", "EP-SEQ-02", "EP-SEQ-03", "EP-SEQ-04", "EP-SEQ-05"], "local", command=[PY, "code/s10_seq_quality.py"], res={"cpu": 1, "ram_mb": 1024})
stage("e-netsolp", WF, "Netsolp solubility (platform) for all arms", "Netsolp", "platform", [from_stage("e-seq-quality", "raw/seqq/numbering.csv")], {"prediction_type": "S"}, ["e-seq-quality"], ["raw/seqq/netsolp.csv"], ["EP-SEQ-05"], "remote")
stage("e-stabddg-optional", WF, "optional Stability-Binding DDG (CTRL-MUT1 vs CTRL-REF; candidates vs CTRL-REF), all arms or none", "stability-binding-ddg", "platform StaB-ddG",
      [from_stage("e-build-arms", "raw/arms/build_manifest.json")], {"note": "sign verified on first batch; optional tier"}, ["e-build-arms"], ["raw/stabddg/"], ["EP-SEQ-06"], "remote")
stage("e-benchmark-csv", WF, "benchmark_comparison.csv to frozen 13-column contract + metrics.json + shortlist.csv + designed_sequences.fasta + report.md", "MAIN bundle builder", "manual+local",
      [from_stage("e-tc02-chem", "raw/tc02/summary.csv"), from_stage("e-tc03-sasa", "raw/tc03/summary.csv"), from_stage("e-tc05-prodigy", "raw/tc05/summary.csv"), from_stage("e-md-analysis", "raw/tc04/md_analysis.json"), from_stage("e-seq-quality", "raw/seqq/seq_quality.json")],
      {"column_contract": "metric|arm_or_comparator|basis|published_value|published_scope|new_value|units|convention_definition|comparability|value_class|replicate_detail|sources|notes", "anchors": "9 published rows source_reported"},
      ["e-tc02-chem", "e-tc03-sasa", "e-tc05-prodigy", "e-tc10-qc", "e-md-analysis", "e-seq-quality", "e-netsolp", "e-tc01-predict"], ["results/designed_sequences.fasta", "results/shortlist.csv", "results/metrics.json", "results/benchmark_comparison.csv", "results/report.md", "results/structures/", "results/raw/"], [], "local", command=[PY, "code/s11_bundle.py"], res={"cpu": 1, "ram_mb": 2048})

plan = {"workflows": [{"id": WF, "objective": "WF-A: reference-derived fixed-backbone CDR refinement (AntiBMPNN library) evaluated under a matched paper-exact-E1 spine with full side chains, glycan proxy, Prodigy, MD stability and sequence quality vs CTRL-REF and the Mut1 published control"}],
        "endpoints": endpoints, "stages": stages}
(ROOT/"execution").mkdir(exist_ok=True)
(ROOT/"execution/plan.json").write_text(json.dumps(plan, indent=1))
print("stages:", len(stages), "endpoints:", len(endpoints), "plan sha:", sha(ROOT/"execution/plan.json")[:16])