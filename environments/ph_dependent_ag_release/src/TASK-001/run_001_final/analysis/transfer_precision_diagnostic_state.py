"""Transfer physical checkpoint state through native TRR for precision diagnostics.
Not a full CpH checkpoint restart: protonation positions are supplied explicitly
in the conditional-test MDP and virtual momenta are frozen in these tests.
"""
from pathlib import Path
import subprocess,json,hashlib
import numpy as np
from MDAnalysis.coordinates.TRR import TRRReader
R=Path(__file__).resolve().parents[1];S=R/'equilibration/matched_cph_1ns/pH6.0';D=R/'software_validation/cph_gamd_precision_transfer';D.mkdir(exist_ok=True)
assert not (D/'verification.json').exists()
args=[str(R/'tooling/gromacs_cph_install/bin/gmx'),'trjconv','-f',str(S/'npt.cpt'),'-s',str(S/'npt.tpr'),'-o',str(D/'pH6_0_npt_state.trr'),'-vel']
p=subprocess.run(args,input='System\n',capture_output=True,text=True,timeout=120);(D/'checkpoint_to_trr.stdout.log').write_text(p.stdout+p.stderr)
if p.returncode:print(p.stdout,p.stderr);raise SystemExit(p.returncode)
with TRRReader(str(D/'pH6_0_npt_state.trr')) as reader:
 assert len(reader)==1 and reader.n_atoms==84956;ts=reader[0];assert ts.has_positions and ts.has_velocities and np.isfinite(ts.positions).all() and np.isfinite(ts.velocities).all();assert abs(ts.time-2010)<1e-4
result={'native_converter_returncode':p.returncode,'physical_positions_and_velocities_transferred':True,'atoms':reader.n_atoms,'time_ps':2010,'source_checkpoint':str(S/'npt.cpt'),'destination_trr':str(D/'pH6_0_npt_state.trr'),'source_checkpoint_sha256':hashlib.sha256((S/'npt.cpt').read_bytes()).hexdigest(),'trr_sha256':hashlib.sha256((D/'pH6_0_npt_state.trr').read_bytes()).hexdigest(),'why':'Double build cannot parse this fork\'s custom float CpH checkpoint block. Native same-precision reader plus standard TRR transfers physical state without editing the original checkpoint.','scope':'Conditional-force numerical fixture only; not full CpH restart validation'}
(D/'verification.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
