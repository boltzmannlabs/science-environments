#!/usr/bin/env python3
"""ST1: fresh masked HCDR3 generation with AntiBMPNN on 4g6j_H_L_A.
K=16 candidates from seeds [42,123,7]; fixed positions = all except the
11-residue IMGT HCDR3 (author 105-110,113-117). Native HCDR3 identity and
coordinates are NOT read by this script (evaluator-only custody).
"""
import os, sys, json, subprocess, hashlib, time
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
NR=os.environ.get("TASK_ROOT",ROOT+"/single_target_4g6j_20261126T072534Z")
OUT=f"{NR}/runs/generation"; RAW=f"{OUT}/raw"; os.makedirs(RAW,exist_ok=True)
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
verified=json.load(open(f"{NR}/work/verified_inputs.json"))
freeze=json.load(open(f"{NR}/work/prospective_freeze.json"))
K=freeze["common_candidate_budget_K"]; seeds=freeze["seeds"]
# Author positions of IMGT HCDR3 (from verified feature numbering / historical fixed set)
DESIGN_AUTHOR=[105,106,107,108,109,110,113,114,115,116,117]
PDB="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/inputs_external/chimera_data/structures/4g6j.pdb"
AB="/home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn"
PY="/home/boltzmann10/anaconda3/envs/abmpnn_gpu/bin/python"
W=f"{AB}/antibmpnn_model_weights/antibmpnn_020.pt"
# fixed positions: exclude design author positions for H; all L and A fixed
fixed={}
for chain,maxres in (("H",228),("L",232),("A",149)):
    positions=[i for i in range(1,maxres+1) if not (chain=="H" and i in DESIGN_AUTHOR)]
    fixed[chain]=positions
fixed_path=f"{RAW}/fixed_positions.jsonl"
with open(fixed_path,'w') as f:
    f.write(json.dumps({"4g6j":fixed})+"\n")
chains_path=f"{RAW}/chains.jsonl"
with open(chains_path,'w') as f:
    f.write(json.dumps({"4g6j":{"designed":["H"],"fixed":["L","A"]}})+"\n")
env=dict(os.environ)
for k in ("PYTHONPATH","PYTHONHOME"): env.pop(k,None)
candidates=[]; errors=[]
# Distribute K across seeds: ceil(K/len(seeds)) per seed, cap at K
per=[K//len(seeds) + (1 if i < K%len(seeds) else 0) for i in range(len(seeds))]
for seed,n in zip(seeds,per):
    if n<=0: continue
    tag=f"seed{seed}"
    odir=f"{RAW}/{tag}"; os.makedirs(odir,exist_ok=True)
    cmd=[PY,"Running_AntiBMPNN_run.py","--pdb_path",PDB,"--pdb_path_chains","H",
         "--chain_id_jsonl",chains_path,"--fixed_positions_jsonl",fixed_path,
         "--path_to_model_weights",f"{AB}/antibmpnn_model_weights","--model_name","antibmpnn_020",
         "--seed",str(seed),"--num_seq_per_target",str(n),"--batch_size",str(n),
         "--sampling_temp","0.1","--out_folder",odir]
    t0=time.time()
    try:
        r=subprocess.run(cmd,cwd=AB,capture_output=True,text=True,env=env,timeout=1200)
    except Exception as e:
        errors.append({"seed":seed,"error":str(e)});continue
    el=time.time()-t0
    open(f"{odir}/run.log",'w').write(r.stdout[-20000:]+"\n===STDERR===\n"+r.stderr[-20000:])
    if r.returncode!=0:
        errors.append({"seed":seed,"rc":r.returncode,"stderr_tail":r.stderr[-500:]});continue
    # Parse FASTA outputs: sample headers carry generator score
    import glob
    for fa in sorted(glob.glob(odir+"/**/*.fa",recursive=True))+sorted(glob.glob(odir+"/**/*.fasta",recursive=True)):
        name=None; seq=None; score=None
        for ln in open(fa):
            ln=ln.strip()
            if ln.startswith('>'):
                hdr=ln[1:]
                if 'score=' in hdr:
                    try: score=float(hdr.split('score=')[1].split(',')[0])
                    except: score=None
                name=hdr
            elif ln and name and seq is None:
                seq=ln
        if seq:
            candidates.append({"candidate_id":f"AB_{seed}_{os.path.basename(fa)}",
                               "seed":seed,"generator_score":score,"designed_full_heavy":seq,
                               "source_fa":os.path.relpath(fa,NR),"source_sha256":sha(fa),"elapsed_s":round(el,1)})
# fallback: parse any seqs dir flat
if not candidates:
    import glob
    for fa in sorted(glob.glob(f"{RAW}/**/*",recursive=True)):
        if os.path.isfile(fa) and os.path.getsize(fa)<20000:
            try:
                txt=open(fa).read()
            except: continue
            if '>' in txt and 'EVQL' in txt:
                errors.append({"note":"unparsed_output","path":os.path.relpath(fa,NR)})
out={"stage":"ST1_generate","generator":"AntiBMPNN antibmpnn_020 fixed-backbone",
     "K_requested":K,"K_generated":len(candidates),"seeds":seeds,"per_seed":dict(zip(map(str,seeds),per)),
     "design_author_positions":DESIGN_AUTHOR,
     "native_hcdr3_read_by_generator":False,
     "candidates":candidates,"errors":errors,
     "fixed_positions_sha256":sha(fixed_path),"chains_sha256":sha(chains_path),
     "weights_sha256":sha(W)}
p=f"{OUT}/candidates.json";json.dump(out,open(p,'w'),indent=2)
print(json.dumps({"artifact":p,"sha256":sha(p),"n":len(candidates),"errors":len(errors)},indent=2))
