"""Audit completed restrained preparation, preserving null production endpoints."""
from pathlib import Path
import csv,datetime,hashlib,json,re
import numpy as np
import psutil
R=Path(__file__).resolve().parents[1];Q=R/'equilibration/matched_cph_1ns'
status=json.loads((Q/'status.json').read_text());assert status['state']=='PREPARATION_FINISHED'
summary=[];rows=[];hashes={};elapsed=[];pauses=0;total_ps=0
selection_hash=hashlib.sha256((R/'analysis/non_md/frozen_metric_selections.json').read_bytes()).hexdigest()
for ph,stem in [(6.,'pilot6'),(7.4,'pilot74')]:
    W=Q/('pH'+str(ph));assert json.loads((W/'status.json').read_text())['state']=='COMPLETE'
    for phase,prefix,tpr in [('NVT',stem,'nvt.tpr'),('NPT','npt','npt.tpr')]:
        diagnostic=json.loads((W/(phase+'_accepted.json')).read_text());assert diagnostic['all_declared_equilibration_screens_met'] and all(diagnostic['gates'].values())
        execution=json.loads((W/(phase+'_mdrun.stdout.log.execution.json')).read_text());assert execution['returncode']==0
        pauses+=sum(e['action']=='PAUSED' for e in execution['events']);elapsed.append(execution['elapsed_seconds']);total_ps+=diagnostic['active_duration_ps']
        metadata=json.loads((W/(phase+'_coordinate_timeseries.json')).read_text());assert metadata['frozen_selections_sha256']==selection_hash
        with (W/(phase+'_coordinate_timeseries.csv')).open() as f:part=list(csv.DictReader(f))
        assert len(part)==metadata['frames']==5001
        numeric=np.array([[float(row[k]) for k in ['time_ps','CDR_backbone_RMSD_A','HCDR3_LCDR3_backbone_COM_distance_A']] for row in part]);assert np.isfinite(numeric).all()
        assert abs(numeric[0,0]-diagnostic['phase_start_ps'])<1e-3 and abs(numeric[-1,0]-diagnostic['phase_end_ps'])<1e-3
        assert np.allclose(np.diff(numeric[:,0]),.2,atol=1e-3)
        log=(W/(prefix+'.log')).read_text();samples=list(re.finditer(r'Step\s+Time\s*\n\s*(\d+)\s+([\d.eE+-]+)',log));assert samples and abs(float(samples[-1][2])-diagnostic['phase_end_ps'])<1e-3
        assert 'Finished mdrun' in log and 'LINCS WARNING' not in log.upper()
        rows.extend(part)
        record={'pH':ph,'phase':phase,'duration_ns':diagnostic['active_duration_ps']/1000,'frames':len(part),'temperature_last_half_mean_K':diagnostic['temperature_last_half_mean_K'],'pressure_last_half_mean_bar':diagnostic.get('pressure_last_half_mean_bar'),'density_last_half_mean_kg_m3':diagnostic.get('density_last_half_mean_kg_m3'),'CDR_RMSD_mean_A':float(numeric[:,1].mean()),'CDR_RMSD_min_A':float(numeric[:,1].min()),'CDR_RMSD_max_A':float(numeric[:,1].max()),'loop_COM_distance_mean_A':float(numeric[:,2].mean()),'loop_COM_distance_min_A':float(numeric[:,2].min()),'loop_COM_distance_max_A':float(numeric[:,2].max()),'scope':'RESTRAINED_PREPARATION_ONLY'};summary.append(record)
        for file in [phase+'_accepted.json',phase+'_coordinate_timeseries.csv',phase+'_coordinate_timeseries.json',phase+'_mdrun.stdout.log.execution.json',prefix+'.cpt',prefix+'.gro',prefix+'.edr',prefix+'.xtc',prefix+'.log',tpr]:
            p=W/file;hashes[str(p.relative_to(R))]=hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
for process in psutil.process_iter(['exe','cmdline']):
    if process.info['exe']==str(R/'tooling/gromacs_cph_install/bin/gmx') and 'mdrun' in process.info['cmdline']:
        assert not str(process.cwd()).startswith(str(Q)),'An equilibration mdrun is still active'
with (Q/'equilibration_summary.csv').open('w',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=list(summary[0]));writer.writeheader();writer.writerows(summary)
with (Q/'combined_preparation_coordinate_timeseries.csv').open('w',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
for name in ['equilibration_summary.csv','combined_preparation_coordinate_timeseries.csv']:hashes[str((Q/name).relative_to(R))]=hashlib.file_digest((Q/name).open('rb'),'sha256').hexdigest()
verification={'verified_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'additional_restrained_equilibration_ns':total_ps/1000,'phase_coordinate_records':len(rows),'phase_boundary_note':'Includes the shared NVT/NPT boundary for each pH. Frames are correlated, not independent samples.','completed_phases':summary,'resource_pause_events':pauses,'all_declared_phase_health_screens_met':True,'active_equilibration_mdrun_processes':0,'production_ns':0,'GaMD':False,'PMF_calculated':False,'uncertainty':'Preparation health screens and numerical checks do not establish equilibration convergence, titration calibration accuracy or production-model acceptance.','remaining':'Verified coupled constant-pH/GaMD implementation, production replicas, reweighting, PMFs, sampling support and uncertainty.','artifact_sha256':hashes}
(Q/'verification.json').write_text(json.dumps(verification,indent=2)+'\n');print(json.dumps({k:v for k,v in verification.items() if k!='artifact_sha256'},indent=2))
