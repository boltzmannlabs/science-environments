"""Review finite-temperature, constraint and charge diagnostics for a short CpH pilot."""
from pathlib import Path
import argparse,re,json,csv,hashlib
import numpy as np
R=Path(__file__).resolve().parents[1];D=R/'software_validation/cph_stability_pilot'
a=argparse.ArgumentParser();a.add_argument('--stem',required=True);a.add_argument('--directory',required=True);a.add_argument('--start',type=float,required=True);a.add_argument('--end',type=float,required=True);a.add_argument('--phase',choices=['NVT','NPT'],required=True);args=a.parse_args();stem=args.stem;W=Path(args.directory)
def xvg(path):
    lines=path.read_text().splitlines();legends={int(m.group(1)):m.group(2) for line in lines if (m:=re.search(r'@\s+s(\d+)\s+legend\s+"([^"]+)"',line))}
    values=np.array([[float(x) for x in line.split()] for line in lines if line.strip() and not line.startswith(('#','@'))]);assert values.ndim==2 and np.isfinite(values).all();return values,legends
def params(path):
    out={}
    for line in path.read_text().splitlines():
        s=line.split(';')[0]
        if '=' in s:k,v=s.split('=',1);out[k.strip()]=v.strip()
    return out
mdp=params(W/(stem+'.mdp'));energy,leg=xvg(W/(stem+'_energy.xvg'));energy=energy[(energy[:,0]>=args.start-1e-6)&(energy[:,0]<=args.end+1e-6)];tcol=next(i+1 for i,v in leg.items() if v=='Temperature');temp=energy[energy[:,0]>=(args.start+args.end)/2,tcol]
files=sorted(W.glob(stem+'_lambda-coord-*.xvg'),key=lambda p:int(re.search(r'coord-(\d+)',p.name).group(1)))
arrays=[xvg(p)[0] for p in files];assert len(arrays)==82 and all(np.array_equal(v[:,0],arrays[0][:,0]) for v in arrays)
X=np.array([v[:,1] for v in arrays]).T;times=arrays[0][:,0];mask=(times>=args.start-1e-6)&(times<=args.end+1e-6);X=X[mask];times=times[mask]
# Expand the preprocessed, actual simulation topology to global atom order.
molecule_atoms={};molecules=[];current=None;section=None
for line in (D/'min1_processed.top').read_text().splitlines():
    line=line.split(';')[0].strip()
    if not line or line.startswith('#'):continue
    if line.startswith('['):section=line.strip('[] ').strip();continue
    f=line.split()
    if section=='moleculetype':current=f[0];molecule_atoms[current]=[];section=None
    elif section=='atoms':molecule_atoms[current].append(float(f[6]))
    elif section=='molecules':molecules.append((f[0],int(f[1])))
basecharges=np.concatenate([np.tile(molecule_atoms[name],n) for name,n in molecules]);assert len(basecharges)==84956
idx={};group=None
for line in (W/'index.ndx').read_text().splitlines():
    line=line.strip()
    if line.startswith('['):group=line.strip('[] ').strip();idx[group]=[]
    elif line:idx[group].extend(int(x)-1 for x in line.split())
bytype={}
for j in range(1,int(mdp['lambda-dynamics-number-lambda-group-types'])+1):
    key='lambda-dynamics-group-type'+str(j)+'-';bytype[mdp[key+'name']]={k[len(key):]:v for k,v in mdp.items() if k.startswith(key)}
used=set();coeff=[];constant=0.;site_details=[];simplex_errors=[];column=0
for j in range(1,int(mdp['lambda-dynamics-number-atom-collections'])+1):
    key='lambda-dynamics-atom-set'+str(j)+'-';p=bytype[mdp[key+'name']];atoms=idx[mdp[key+'index-group-name']];assert not used.intersection(atoms);used.update(atoms)
    q0=np.array([float(v) for v in p['state-0-charges'].split()]);n=int(p['n-states']);assert len(atoms)%len(q0)==0;repeat=len(atoms)//len(q0)
    # Matches ConstantPH::setLambdaCharges: sum_i [(1-lambda_i)qA + lambda_i qB_i].
    constant+=n*repeat*float(q0.sum());weights=[]
    for state in range(1,n+1):
        q1=np.array([float(v) for v in p['state-'+str(state)+'-charges'].split()]);assert len(q1)==len(q0);weights.append(repeat*float((q1-q0).sum()))
    coeff.extend(weights)
    if n>1:simplex_errors.append(float(np.max(np.abs(X[:,column:column+n].sum(axis=1)-1))))
    site_details.append({'atom_set':j,'type':mdp[key+'name'],'number_atoms':len(atoms),'lambda_columns_1based':list(range(column+1,column+n+1)),'charge_slopes_e':weights});column+=n
assert column==X.shape[1]
fixed=np.delete(basecharges,sorted(used)).sum();constant+=float(fixed);weights=np.array(coeff);q=constant+X@weights
initial_lambdas=np.array([float(v) for j in range(1,int(mdp['lambda-dynamics-number-atom-collections'])+1) for v in mdp['lambda-dynamics-atom-set'+str(j)+'-initial-lambda'].split()]);assert len(initial_lambdas)==len(weights)
initial_reconstructed_charge=float(constant+initial_lambdas@weights);topology_base_charge=float(basecharges.sum())
# The raw topology uses fully protonated titratable templates. CpH replaces their charges
# using the declared initial lambdas, so raw and effective topology sums need not agree.
# Test the explicit neutral-buffer setup policy against the effective initialized system.
assert abs(initial_reconstructed_charge)<1e-4,initial_reconstructed_charge
# cphmd emits lambda values to four decimals: bound the maximum reconstructed-charge error.
charge_rounding_bound=float(.5e-4*np.abs(weights).sum());charge_tol=charge_rounding_bound+1e-4
log=(W/(stem+'.log')).read_text();check=(W/(stem+'_check.stdout.log')).read_text();frames=re.search(r'Coords\s+(\d+)\s+([\d.]+)',check);assert frames
complete='Finished mdrun' in log and abs(float(times[-1])-args.end)<1e-4
mean=float(temp.mean());no_lincs='LINCS WARNING' not in log.upper()
gates={'completed_requested_phase':complete,'last_half_temperature_mean_within_5pct':bool(abs(mean-310)<=.05*310),'finite_energies_and_lambdas':bool(np.isfinite(energy).all() and np.isfinite(X).all()),'lambda_native_bounds':bool(X.min()>-.15 and X.max()<1.15),'no_LINCS_warning':no_lincs,'net_charge_within_XVG_rounding_bound':bool(np.abs(q).max()<=charge_tol),'multistate_simplex_within_XVG_rounding_bound':bool(max(simplex_errors,default=0)<=.00015+1e-5)}
if args.phase=='NPT':
    density_col=next(i+1 for i,v in leg.items() if v=='Density');pressure_col=next(i+1 for i,v in leg.items() if v=='Pressure')
    middle=(args.start+args.end)/2;early=energy[energy[:,0]<middle,density_col];late=energy[energy[:,0]>=middle,density_col]
    density_drift=float(abs(late.mean()-early.mean())/late.mean());pressure_mean=float(energy[energy[:,0]>=middle,pressure_col].mean())
    gates['positive_finite_density']=bool(np.isfinite(late).all() and (late>0).all())
    gates['density_half_mean_relative_change_below_2pct']=bool(density_drift<.02)
    gates['last_half_mean_pressure_within_100_bar_of_target']=bool(abs(pressure_mean-1)<100)
result={'pH':float(mdp['lambda-dynamics-simulation-ph']),'temperature_target_K':310,'phase':args.phase,'phase_start_ps':args.start,'phase_end_ps':args.end,'active_duration_ps':args.end-args.start,'steps':int(round((args.end-args.start)/float(mdp['dt']))),'timestep_ps':float(mdp['dt']),'coordinate_frames_in_file':int(frames.group(1)),'temperature_last_half_mean_K':mean,'temperature_last_half_std_K':float(temp.std(ddof=1)),'recorded_temperature_min_K':float(energy[:,tcol].min()),'recorded_temperature_max_K':float(energy[:,tcol].max()),'lambda_count':X.shape[1],'lambda_frames':X.shape[0],'lambda_min':float(X.min()),'lambda_max':float(X.max()),'max_absolute_reconstructed_charge_e':float(np.abs(q).max()),'initial_reconstructed_charge_e':initial_reconstructed_charge,'topology_base_charge_e':topology_base_charge,'charge_rounding_bound_e':charge_rounding_bound,'max_reconstructed_charge_drift_e':float(np.ptp(q)),'max_multistate_simplex_error':max(simplex_errors,default=0),'gates':gates,'all_declared_equilibration_screens_met':all(gates.values()),'scope':'Restrained conventional-CpH preparation diagnostics; NOT GaMD, production, titration calibration or proof of convergence','GaMD':False,'production_ns':0,'charge_method':'Native interpolation, actual preprocessed topology, native atom index groups and recorded lambdas; precision-limited by four-decimal XVG export','atom_sets':site_details}
if args.phase=='NPT':result.update({'density_last_half_mean_kg_m3':float(late.mean()),'density_relative_half_mean_change':density_drift,'pressure_last_half_mean_bar':pressure_mean})
with (W/(stem+'_charge_conservation.csv')).open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['time_ps','reconstructed_system_charge_e','rounding_bound_e']);w.writerows(zip(times,q,np.repeat(charge_rounding_bound,len(times))))
(W/(stem+'_diagnostics.json')).write_text(json.dumps(result,indent=2)+'\n')
np.savetxt(W/(stem+'_lambda_timeseries.csv'),np.column_stack([times,X]),delimiter=',',header=','.join(['time_ps']+['lambda_'+str(i+1) for i in range(X.shape[1])]),comments='')
print(json.dumps({k:v for k,v in result.items() if k!='atom_sets'},indent=2))
