"""Create separate diagnostic source/build trees for restart seam tracing."""
from pathlib import Path
import hashlib,json,shutil
R=Path(__file__).resolve().parents[1];T=R/'tooling';src=T/'gromacs_cph_live_source';dst=T/'gromacs_cph_restart_diagnostic_source';assert not dst.exists();shutil.copytree(src,dst,symlinks=True)
p=dst/'src/gromacs/mdrun/md.cpp';s=p.read_text();marker='        do_md_trajectory_writing(fplog, cr, nfile, fnm, step, step_rel, t, ir, state, state_global,';assert s.count(marker)==1
instrument='''        // Diagnostic-only: capture pre-checkpoint step state and force before update.
        if (step >= 1005699 && step <= 1005702 && MASTER(cr) && constantph)
        {
            const char* label = std::getenv("SCI_RESTART_TRACE_LABEL");
            GMX_RELEASE_ASSERT(label != nullptr, "Missing SCI_RESTART_TRACE_LABEL");
            const std::string path = std::string("restart-seam-") + label + ".txt";
            FILE* trace = std::fopen(path.c_str(), "a");
            GMX_RELEASE_ASSERT(trace != nullptr, "Cannot open restart trace");
            std::fprintf(trace, "STEP %lld FIRST %d LAST %d TIME %.17g NATOMS %d LAMBDAS %zu\\n",
                    static_cast<long long>(step), int(bFirstStep), int(bLastStep), t,
                    state->natoms, constantph->lambdaCoordinates().size());
            for (int i = 0; i < state->natoms; ++i)
            {
                const auto& force = f.view().force()[i];
                std::fprintf(trace, "A %d %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g\\n", i,
                    double(state->x[i][0]), double(state->x[i][1]), double(state->x[i][2]),
                    double(state->v[i][0]), double(state->v[i][1]), double(state->v[i][2]),
                    double(force[0]), double(force[1]), double(force[2]));
            }
            int lambdaIndex = 0;
            for (const auto& lambda : constantph->lambdaCoordinates())
                std::fprintf(trace, "L %d %.17g %.17g\\n", lambdaIndex++, double(lambda.x), double(lambda.v));
            std::fclose(trace);
        }
'''
s=s.replace(marker,instrument+marker);s='#include <cstdio>\n#include <cstdlib>\n#include <string>\n'+s;p.write_text(s)
out=T/'experimental_cph_gamd_restart_diagnostic';out.mkdir();(out/'provenance.json').write_text(json.dumps({'original_sha256':hashlib.sha256((src/'src/gromacs/mdrun/md.cpp').read_bytes()).hexdigest(),'diagnostic_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'scope':'Read-only step-local diagnostic output, no integration changes','production_gate_open':False},indent=2)+'\n');print(out)
