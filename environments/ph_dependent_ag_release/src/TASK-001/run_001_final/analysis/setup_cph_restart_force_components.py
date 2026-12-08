"""Prepare isolated component snapshot instrumentation; preserve prior diagnostic source."""
from pathlib import Path
import shutil,json,hashlib
R=Path(__file__).resolve().parents[1];T=R/'tooling';old=T/'gromacs_cph_restart_diagnostic_source';new=T/'gromacs_cph_component_diagnostic_source';assert not new.exists();shutil.copytree(old,new,symlinks=True)
p=new/'src/gromacs/mdlib/sim_util.cpp';s=p.read_text();s='#include <cstdio>\n#include <cstdlib>\n#include <string>\n'+s
anchor='    if (stepWork.computeListedForces)\n    {\n        /* Check whether we need to take into account PBC in listed interactions */';assert s.count(anchor)==1
snapshot='''    // Read-only snapshots of the cumulative native force buffer at the seam.
    const auto sciTraceComponent = [&](const char* component) {
        if (step != 1005700 || !MASTER(cr)) return;
        GMX_RELEASE_ASSERT(!fr->useMts && !useOrEmulateGpuNb, "Trace requires single-level CPU forces");
        const char* label = std::getenv("SCI_RESTART_TRACE_LABEL");
        GMX_RELEASE_ASSERT(label != nullptr, "Missing trace label");
        const std::string name = std::string("component-") + label + "-" + component + ".txt";
        FILE* f = std::fopen(name.c_str(), "w");
        GMX_RELEASE_ASSERT(f != nullptr, "Cannot open component trace");
        const auto buffer = forceOutMtsLevel0.forceWithShiftForces().force();
        for (int i=0; i<mdatoms->homenr; ++i)
            std::fprintf(f, "%d %.17g %.17g %.17g\\n", i, double(buffer[i][0]), double(buffer[i][1]), double(buffer[i][2]));
        std::fclose(f);
    };
    sciTraceComponent("after_short_range_nonbonded");
'''
s=s.replace(anchor,snapshot+anchor)
anchor2='    if (stepWork.computeSlowForces)\n    {\n        calculateLongRangeNonbondeds(';assert s.count(anchor2)==1;s=s.replace(anchor2,'    sciTraceComponent("after_listed_and_bias");\n\n'+anchor2)
anchor3='    wallcycle_stop(wcycle, ewcFORCE);\n\n    // VdW dispersion correction';assert s.count(anchor3)==1;s=s.replace(anchor3,'    sciTraceComponent("after_long_range");\n\n'+anchor3);p.write_text(s)
base=T/'experimental_cph_gamd_live/listed_forces_overlay.cpp';out=T/'experimental_cph_gamd_component_diagnostic';out.mkdir();z=base.read_text();mark='        if(original.computeVirial()) {';assert z.count(mark)==1
extra='''        if (fr->sciCphGamdStep == 1005700) {
            const char* label=std::getenv("SCI_RESTART_TRACE_LABEL");
            if (!label) throw std::runtime_error("Missing component trace label");
            const std::string name=std::string("component-")+label+"-bias_correction.txt";
            FILE* trace=std::fopen(name.c_str(),"w");
            if (!trace) throw std::runtime_error("Cannot open bias correction trace");
            for (int atom=0; atom<natoms; ++atom)
                std::fprintf(trace,"%d %.17g %.17g %.17g\\n",atom,
                    double(correction*torsionForces[atom][0]),double(correction*torsionForces[atom][1]),double(correction*torsionForces[atom][2]));
            std::fclose(trace);
        }
'''
z=z.replace(mark,extra+mark);(out/'listed_forces_overlay.cpp').write_text(z);shutil.copy2(T/'experimental_cph_gamd_live/cph_gamd_fixed.hpp',out/'cph_gamd_fixed.hpp');(out/'provenance.json').write_text(json.dumps({'scope':'Read-only cumulative force buffer and explicit GaMD correction at seam; not production','source_original_sha256':hashlib.sha256((old/'src/gromacs/mdlib/sim_util.cpp').read_bytes()).hexdigest(),'source_instrumented_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'overlay_original_sha256':hashlib.sha256(base.read_bytes()).hexdigest(),'overlay_instrumented_sha256':hashlib.sha256(z.encode()).hexdigest(),'production_gate_open':False},indent=2)+'\n')
