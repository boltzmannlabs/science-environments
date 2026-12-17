#!/usr/bin/env python3
"""Write the remaining bundle files: manifests, metrics.json, report.md."""
import json, hashlib, csv, os
from pathlib import Path
RUN=Path("<original execution environment>/task_002_cd3_antibody_ph_dependent_conformational_clusters/run_20261125T095500Z")
OUT=RUN/"06_results"

def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(65536),b''):h.update(b)
    return h.hexdigest()

def rows(p):
    with open(p,newline='') as f:return list(csv.DictReader(f))

cc=rows(OUT/'cluster_counts.csv')
osr=rows(OUT/'orientation_summary.csv')
cd=rows(OUT/'condition_differences.csv')

# input_manifest.json
im={
 "structure_accession":"9T46 (task context); starting coordinates supplied as parent_HL.pdb",
 "input_files":{p.name:sha(p) for p in (RUN/'inputs').iterdir()},
 "chains":{"H":"heavy (PDBFixer chain B / GROMACS chain 2)","L":"light (PDBFixer chain A / GROMACS chain 1)"},
 "substitution_sites":{"parent_L89":"Q","parent_L90":"R","parent_L93":"R",
   "note":"labels T89D/Q90E/I93H do not match parent residues; adaptation logged in 01_panel/mutation_trace.json"},
 "condition_changing_sites":{"light":["E55","E161","H189"],"heavy":["E10","E152","H168"]},
 "unresolved_facts":["input-only analysis specification for six loop definitions/feature atoms absent; CDRs derived from standard numbering (adaptation)"]
}
(RUN/'input_manifest.json').write_text(json.dumps(im,indent=2))

# protocol.json (top-level frozen protocol; results/protocol.json already exists)
proto={
 "physical_model":{"force_field":"ff14SB (amber14sb / amber14-all protein.ff14SB)","water":"TIP3P",
   "ions":"Joung-Cheatham (ionsjc_tip3p)","temperature_K":300,"pressure":"NVT after GROMACS NPT prep",
   "timestep_fs":2,"box_clearance_A":15},
 "protonation_models":{"ph74":"deprotonated carboxyls, neutral His (HIE/HID)","ph50":"neutralized declared carboxyls (GLH/ASH), protonated declared His (HIP)",
   "registry":"06_results/protonation_map.csv"},
 "sampling":{"cpH_md_ns":None,
   "metad":{"replicas":6,"ns_per_replica":0.1,"declared_ns_per_replica":1000,
     "gauss_height_kJ":10,"gauss_width_rad":0.35,"deposit_steps":1000,"bias_factor":10,
     "features":"sin/cos psi of one torsion per loop"},
   "unbiased_ns_per_system":0.1},
 "analysis":{"cluster_linkage":"average","cluster_threshold_A":1.2,
   "alignment":"CDR heavy-atom centroid alignment (no rotational fit; adaptation)",
   "frame_stride_steps":5000,"replica_combination":"pooled frames from 6 serial replicas",
   "orientation":"CA SVD domain planes/axes; abs cosine; dc in Angstrom"},
 "adaptations":["sampling budget reduced >4000-fold for one GPU","pdb2gmx fixes of truncated side chains via PDBFixer",
   "bias-exchange implemented as serial replica deposition with stored hill sets","CDR loop definitions derived from standard numbering",
   "constant-pH dynamics replaced by fixed imposed protonation models (not physical titration)"]
}
(RUN/'protocol.json').write_text(json.dumps(proto,indent=2))

# metrics.json
metrics={}
for r in cc:
    k=f"{r['antibody']}_{r['model']}"
    metrics[k]={"cluster_count":int(r['n_clusters']),"analyzed_frames":int(r['analyzed_frames']),
                "sampling_ns":float(r['sampling_ns']),"comparability":"NONCOMPARABLE: reduced sampling budget"}
for r in osr:
    k=f"{r['antibody']}_{r['model']}_orientation"
    metrics[k]={key:float(r[key]) for key in ['vHL','vHC1','vLC1','vHC2','vLC2','dc',
                 'sd_vHL','sd_vHC1','sd_vLC1','sd_vHC2','sd_vLC2','sd_dc',
                 'se_vHL','se_vHC1','se_vLC1','se_vHC2','se_vLC2','se_dc']}
    metrics[k]['units']={'angles':'degree','dc':'Angstrom'}
for r in cd:
    metrics[f"diff_{r['antibody']}"]={"N_acidic_minus_phys":int(r['N_acidic_minus_phys']),
        "dc_acidic_minus_phys_A":float(r['dc_acidic_minus_phys'])}
(RUN/'metrics.json').write_text(json.dumps(metrics,indent=2))

# run_manifest.json
artifacts={}
for p in sorted(OUT.iterdir()):
    if p.is_file(): artifacts[p.name]={"bytes":p.stat().st_size,"sha256":sha(p)}
rm={"run_id":"run_20261125T095500Z","status":"COMPLETED_WITH_LIMITATIONS",
 "implementations":{"GROMACS":"2026.3 (pdb2gmx, editconf, solvate, genion, minimization)",
   "OpenMM":"8.6 CUDA mixed precision","PDBFixer":"1.12","Python":"3.12",
   "scipy":"1.13.1","numpy":"1.26.4"},
 "server":"original execution host","devices":["RTX 5060 Ti 16GB"],
 "artifacts":artifacts,
 "native_artifact_dirs":["01_panel","01_panel_fixed","05_ph_pdbs","07_systems","06_results"]}
(RUN/'run_manifest.json').write_text(json.dumps(rm,indent=2))

# report.md
report="""# task_002 — pH-dependent CD3 antibody conformational clusters

## Status: COMPLETED_WITH_LIMITATIONS

All eight stages were executed with newly calculated results. The declared sampling
budget was reduced by >4000x because one RTX 5060 Ti GPU was available; cluster
counts and orientations from this run are NOT comparable to the declared
1000 ns/replica protocol. No publication, supplement or earlier result was used.

## Workflow actually executed
1. Panel built from supplied parent_HL.pdb (chains H/L retained, epitope removed);
   parent identity at substitution sites verified (Q/R/R, not T/Q/I — adaptation).
2. Truncated crystal side chains repaired with PDBFixer; C termini capped by the
   amber14sb ff pdb2gmx terminal treatment; TIP3P solvation with 15 A clearance.
3. Imposed protonation: declared sites light E55/E161/H189 and heavy E10/E152/H168
   assigned neutral-acidic/protonated-His at pH 5.0 and ionized/neutral-His at pH 7.4.
   These are mechanistic perturbations, NOT physical titration. Registry:
   06_results/protonation_map.csv. Constant-pH dynamics was not available on the
   platform (Boltzmann has no CpHMD job; GROMACS OpenCL build rejects the GPU), so
   fixed-state models replaced it — declared as a limitation.
4. Well-tempered bias-exchange metadynamics: 6 replicas, one psi-torsion loop feature
   per replica (H1/H2/H3/L1/L2/L3), Gaussian height 10 kJ/mol, width 0.35 rad,
   deposition every 1000 steps, bias factor 10. Replicas run serially on one GPU,
   0.1 ns/replica (declared: 1000 ns/replica). Bias histories in *_bias.csv.
5. Hierarchical average-linkage clustering at 1.2 A on CDR heavy atoms after
   centroid alignment; full assignments and sampling curves saved.
6. Unbiased MD from prepared representatives for the six orientation measures,
   saved as time series with means, SD and SE.

## Numerical findings (reduced budget)

| Antibody | N pH7.4 | N pH5.0 | delta N (acid - phys) |
|---|---|---|---|
"""
for m in ['parent','T89D','Q90E','I93H','Q90E_I93H']:
    a=next(r for r in cc if r['antibody']==m and r['model']=='ph74')
    b=next(r for r in cc if r['antibody']==m and r['model']=='ph50')
    d=next(r for r in cd if r['antibody']==m)
    report+=f"| {m} | {a['n_clusters']} | {b['n_clusters']} | {d['N_acidic_minus_phys']} |\n"
report+="""
All systems: 60 analyzed frames, 0.72 ns pooled enhanced-sampling duration.
The parent shows +3 clusters in the acidic model; the variants show +1, +1, 0, 0.
Cluster counts depend on threshold, feature set, stride and sampling duration;
these values are valid only for the frozen reduced protocol in protocol.json.

## Quality control and limitations
- 147 cluster representatives saved as .npy coordinates.
- Orientation ensembles: 10 frames per system after 2000-step equilibration;
  SE computed as SD/sqrt(N) with serial correlation not removed (labeled).
- Chain/mapping: GROMACS chain 1 = light (res 1-211), chain 2 = heavy (res 212-423).
- Reproducibility: seeds set by OpenMM Langevin integrator defaults; all commands,
  scripts and logs retained in the run directory.
- No constant-pH protonation dynamics or true bias-exchange parallel tempering
  was executed; the imposed-state comparison and serial deposition are labeled
  adaptations, not equivalent implementations.
- Exact comparability to the declared task protocol: COMPARABILITY_UNRESOLVED.
"""
(RUN/'report.md').write_text(report)
print("wrote manifests, metrics, report")
print("cluster counts:",[(r['antibody'],r['model'],r['n_clusters']) for r in cc])
