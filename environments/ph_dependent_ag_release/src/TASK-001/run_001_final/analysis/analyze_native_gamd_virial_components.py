"""Compare native virials directly, separating pressure's kinetic contribution.
Reuses existing force/strain evaluations; runs no molecular dynamics.
"""
from pathlib import Path
import csv,json,os,re,subprocess
import numpy as np
R=Path(__file__).resolve().parents[1];F=R/'software_validation/cph_gamd_native_gradients_double';D=R/'software_validation/cph_gamd_unconstrained_virial_double';G=R/'tooling/gromacs_cph_double_install/bin/gmx_d'
fields=['Vir-'+a+b for a in 'XYZ' for b in 'XYZ']+['Pres-'+a+b for a in 'XYZ' for b in 'XYZ']+['Kinetic-En.','Temperature']
terms={}
for name in ['baseline','biased']:
 W=D/name;p=subprocess.run([str(G),'energy','-f','probe.edr','-o','virial_components.xvg','-dp'],cwd=W,input='\n'.join(fields)+'\n0\n',capture_output=True,text=True,timeout=60);(W/'virial_components.stdout.log').write_text(p.stdout+p.stderr);assert p.returncode==0
 lines=(W/'virial_components.xvg').read_text().splitlines();legend={int(m.group(1)):m.group(2) for line in lines if (m:=re.search(r'@\s+s(\d+)\s+legend\s+"([^"]+)"',line))};values=np.array([[float(x) for x in line.split()] for line in lines if line.strip() and not line.startswith(('@','#'))]);terms[name]={legend[i]:float(values[0,i+1]) for i in legend}
fixtures=json.loads((F/'fixtures.json').read_text());record=list(csv.DictReader((F/'biased/cph-gamd-fixed-evaluations.csv').open()));boost=np.array([float(r['boost_kJ_mol']) for r in record]);checks=[]
for i in range(49,len(fixtures),2):
 f=fixtures[i];a=f['a'];b=f['b'];field='Vir-'+'XYZ'[a]+'XYZ'[b];native=2*(terms['biased'][field]-terms['baseline'][field]);h=f['delta']
 fd=(boost[i+1]-boost[i])/(2*h) if a==b else (boost[0]-boost[i])/h
 tolerance=.5+.02*abs(fd);checks.append({'component':field,'twice_native_virial_difference_kJ_mol':float(native),'finite_difference_kJ_mol':float(fd),'absolute_error':float(abs(native-fd)),'original_tolerance':float(tolerance),'met':bool(abs(native-fd)<=tolerance)})
result={'scope':'Direct virial comparison from existing native calculations; no new MD and no relaxed tolerance','native_energy_terms':terms,'kinetic_energy_change_kJ_mol':terms['biased']['Kinetic En.']-terms['baseline']['Kinetic En.'],'checks':checks,'all_direct_virial_checks_met':all(x['met'] for x in checks),'previous_pressure_based_report_preserved':str(D/'verification.json'),'production_gate_open':False}
(D/'direct_virial_verification.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
