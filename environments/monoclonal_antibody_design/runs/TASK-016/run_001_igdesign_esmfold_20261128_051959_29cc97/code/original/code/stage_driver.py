#!/usr/bin/env python
"""MAIN-owned stage driver for task_016 run_001.

Usage: python code/stage_driver.py <STAGE_ID> [extra args]
Executes the frozen scientific work for one ledger stage and writes declared outputs.
"""
import sys, os, json, hashlib, shutil, subprocess
from pathlib import Path

RUN = Path(__file__).resolve().parent.parent
CODE = RUN / 'code'

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def s0_identity_freeze():
    """Verify identity, chain map, CDR indices, produce identity_verification.json."""
    from Bio.PDB import PDBParser
    from Bio.SeqUtils import seq1
    nat = json.loads((RUN/'inputs/native_cdrs.json').read_text())
    st = PDBParser(QUIET=True).get_structure('5J13', str(RUN/'inputs/5J13.pdb'))
    seqs = {c.id: ''.join(seq1(r.get_resname()) for r in c) for c in st[0]}
    vh, vl = seqs['C'], seqs['B']
    checks = {
        'chain_map': {'A':'TSLP antigen','B':'VL lambda','C':'VH+CH1'},
        'vh_122aa_present': nat['vh_122aa'] in vh,
        'vl_108aa_present': nat['vl_108aa'] in vl,
        'cdr_indices': {cd: vh.find(seq) for cd,seq in nat['native_cdr'].items()},
        'cdr_lengths': {cd: len(seq) for cd,seq in nat['native_cdr'].items()},
        'csv_hash': sha(RUN/'inputs/Tezepelumab-TSLP.csv'),
        'cif_hash': sha(RUN/'inputs/5J13.cif'),
        'pdb_hash': sha(RUN/'inputs/5J13.pdb'),
    }
    assert checks['vh_122aa_present'] and checks['vl_108aa_present'], 'native VH/VL not found'
    assert checks['cdr_indices'] == {'hcdr1':25,'hcdr2':50,'hcdr3':96}, checks['cdr_indices']
    assert checks['cdr_lengths'] == {'hcdr1':8,'hcdr2':8,'hcdr3':15}
    out = {'stage':'S0_identity_freeze','verified':checks,'status':'pass'}
    (RUN/'inputs/identity_verification.json').write_text(json.dumps(out,indent=2))
    print('S0 PASS', json.dumps(checks['cdr_indices']))

def s1_generate(scope, tag='r1'):
    """Run IgDesign masked native reconstruction for one scope.
    tag: versioned output suffix matching the active ledger stage."""
    import yaml, torch
    from pytorch_lightning import seed_everything
    cfg = json.loads((RUN/'inputs/execution_records/stage_manifest.json').read_text())['decisions']
    # exact config
    regions = {'hcdr1': list(range(25,33)), 'hcdr2': list(range(50,58)), 'hcdr3': list(range(96,111))}
    order = ['hcdr1','hcdr2','hcdr3'] if scope=='HCDR123' else ['hcdr3']
    icfg = {
      'structure_path': str(RUN/'inputs/5J13.pdb'),
      'lmdesign_checkpoint':'/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/ckpts/igdesign_acvr2b_holdout.ckpt',
      'pmpnn_checkpoint':'/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/ckpts/igmpnn_acvr2b_holdout.ckpt',
      'save_path': str(RUN/f'raw/{scope.lower()}_samples_{tag}.csv'),
      'region_order': order,
      'lmdesign_num_decoding_orders':10,'lmdesign_num_pmpnn_seqs':10,'lmdesign_num_lm_seqs':1,
      'lmdesign_pmpnn_logit_temperature':0.5,'lmdesign_output_logit_temperature':0.5,
      'independent_loss':True,'condition_on_light_chain':True,'condition_on_antigen':True,
      'predict_light_chain':False,'batch_size':1,'num_batches':1,'random_seed':0,
      'epitope_idxs_or_all':'all','antigen_chain_id':'A','heavy_chain_id':'C','light_chain_id':'B',
      'regions':{r:{'positions':regions[r],'chain':'heavy'} for r in order},
    }
    cfg_path = RUN/f'code/igdesign_{scope.lower()}.yaml'
    cfg_path.write_text(yaml.safe_dump(icfg))
    # memory-safe wrapper (6 patches) via subprocess in igdesign env
    wrapper = CODE/'run_igdesign_mmap.py'
    env = os.environ.copy()
    for k in ('PYTHONPATH','PYTHONHOME'): env.pop(k,None)
    env['HF_HUB_OFFLINE']='1'; env['TRANSFORMERS_OFFLINE']='1'
    r = subprocess.run(['/home/boltzmann10/anaconda3/envs/igdesign/bin/python',str(wrapper),str(cfg_path)],
                       env=env, cwd=str(RUN), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    (RUN/f'logs/igdesign_{scope.lower()}.log').write_text(r.stdout)
    print(r.stdout[-2500:])
    if r.returncode != 0: raise SystemExit(f'IgDesign {scope} failed rc={r.returncode}')
    # AAR
    sys.path.insert(0,str(CODE))
    from compute_aar import analyze_scope
    aar = analyze_scope(str(RUN/f'raw/{scope.lower()}_samples_{tag}.csv'), order)
    aar_path = RUN/f'raw/{scope.lower()}_aar_{tag}.json'
    (aar_path).write_text(json.dumps(aar,indent=2))
    print(f'S1 {scope} done: {aar["n_samples"]} samples, 1-shot mean AAR {aar["one_shot"]["mean_aar"]:.3f}')

def _active_version(base):
    """Return the version suffix of the active (non-superseded) stage for base."""
    import sqlite3, re
    db=sqlite3.connect(RUN/'.execution/ledger.sqlite3')
    rows=db.execute("SELECT id,state,superseded_by FROM stages WHERE id LIKE ? ORDER BY id",(base+'%',)).fetchall()
    active=[r for r in rows if not r[2] and r[1] in ('planned','launching','running','validating')]
    if not active: return 'r1'
    m=re.search(r'_(r\d+)$',active[-1][0])
    return m.group(1) if m else 'r1'

def main():
    stage = sys.argv[1]
    if stage == 'S0_identity_freeze': s0_identity_freeze()
    elif stage == 'S1_generate_hcdr3': s1_generate('HCDR3', _active_version(stage))
    elif stage == 'S1_generate_hcdr123': s1_generate('HCDR123', _active_version(stage))
    elif stage in ('S2_validity_shortlist','S3_predictor_structures','S4_scrmsd_package','S5_wfb_diagnostic'):
        mod = {'S2_validity_shortlist':'build_shortlist','S3_predictor_structures':'run_predictors',
               'S4_scrmsd_package':'finalize_package','S5_wfb_diagnostic':'wfb_diagnostic'}[stage]
        __import__(mod).main()
    else: raise SystemExit('unknown stage '+stage)

if __name__=='__main__':
    main()
