#!/usr/bin/env bash
# Reusable staged MD pipeline: NVT -> NPT -> production, with equilibration checks.
#
# Usage: run_md_staged.sh <ions.gro> <top_ions.top> <outdir> [nvt_ps] [npt_ps] [prod_ns]
# Requires: gmx on PATH (or set GMX). Production mdp assumes dt=0.002 ps.
set -euo pipefail

GRO="${1:?usage: run_md_staged.sh <ions.gro> <top_ions.top> <outdir> [nvt_ps] [npt_ps] [prod_ns]}"
TOP="${2:?usage: run_md_staged.sh <ions.gro> <top_ions.top> <outdir> [nvt_ps] [npt_ps] [prod_ns]}"
OUT="${3:?usage: run_md_staged.sh <ions.gro> <top_ions.top> <outdir> [nvt_ps] [npt_ps] [prod_ns]}"
NVT_PS="${4:-100}"
NPT_PS="${5:-100}"
PROD_NS="${6:-100}"
GMX="${GMX:-gmx}"
DT_EQ=0.001
DT_PROD=0.002
PS_PER_STEP_EQ=1
STEPS_PER_NS_PROD=500

mkdir -p "$OUT"
cd "$OUT"

run_stage() {  # name tpr gro steps dt
    local name="$1" tpr="$2" gro="$3" steps="$4" dt="$5"
    echo "== $name ($steps steps, dt $dt ps) =="
    "$GMX" mdrun -deffnm "$name" -c "$gro" -s "$tpr" -cp "$name.cpt" \
        -cpi "$name.cpt" > "${name}.log" 2>&1
    if grep -q "Finished mdrun" "${name}.log"; then
        echo "   $name completed"
    else
        echo "   $name FAILED — see ${name}.log"
        grep -E "Fatal|Constraint|LINCS" "${name}.log" | head -3 || true
        exit 1
    fi
}

# ---- NVT ----
cat > nvt.mdp <<EOF
integrator              = md
dt                      = $DT_EQ
nsteps                  = $((NVT_PS / PS_PER_STEP_EQ))
nstxout-compressed      = 500
nstenergy               = 500
nstlog                  = 500
cutoff-scheme           = Verlet
coulombtype             = PME
rcoulomb                = 1.0
rvdw                    = 1.0
constraints             = h-bonds
constraint_algorithm    = lincs
tcoupl                  = V-rescale
tc-grps                 = Protein Non-Protein
tau_t                   = 0.1 0.1
ref_t                   = 300 300
pcoupl                  = no
pbc                     = xyz
gen_vel                 = yes
gen_temp                = 300
gen_seed                = 12345
comm-mode               = Linear
EOF
"$GMX" grompp -f nvt.mdp -c "$GRO" -r "$GRO" -p "$TOP" -o nvt.tpr -maxwarn 3 \
    > grompp_nvt.log 2>&1
run_stage nvt nvt.tpr nvt.gro "$((NVT_PS / PS_PER_STEP_EQ))" "$DT_EQ"

# ---- NPT ----
cat > npt.mdp <<EOF
integrator              = md
dt                      = $DT_EQ
nsteps                  = $((NPT_PS / PS_PER_STEP_EQ))
nstxout-compressed      = 500
nstenergy               = 500
nstlog                  = 500
cutoff-scheme           = Verlet
coulombtype             = PME
rcoulomb                = 1.0
rvdw                    = 1.0
constraints             = h-bonds
constraint_algorithm    = lincs
tcoupl                  = V-rescale
tc-grps                 = Protein Non-Protein
tau_t                   = 0.1 0.1
ref_t                   = 300 300
pcoupl                  = C-rescale
pcoupltype              = isotropic
tau_p                   = 1.0
ref_p                   = 1.0
compressibility         = 4.5e-5
pbc                     = xyz
continuation            = yes
gen_vel                 = no
comm-mode               = Linear
EOF
"$GMX" grompp -f npt.mdp -c nvt.gro -r nvt.gro -t nvt.cpt -p "$TOP" -o npt.tpr \
    -maxwarn 3 > grompp_npt.log 2>&1
run_stage npt npt.tpr npt.gro "$((NPT_PS / PS_PER_STEP_EQ))" "$DT_EQ"

# ---- Production ----
cat > md.mdp <<EOF
integrator              = md
dt                      = $DT_PROD
nsteps                  = $((PROD_NS * STEPS_PER_NS_PROD))
nstxout-compressed      = 5000
nstenergy               = 5000
nstlog                  = 5000
cutoff-scheme           = Verlet
coulombtype             = PME
rcoulomb                = 1.0
rvdw                    = 1.0
constraints             = h-bonds
constraint_algorithm    = lincs
tcoupl                  = V-rescale
tc-grps                 = Protein Non-Protein
tau_t                   = 0.1 0.1
ref_t                   = 300 300
pcoupl                  = C-rescale
pcoupltype              = isotropic
tau_p                   = 1.0
ref_p                   = 1.0
compressibility         = 4.5e-5
pbc                     = xyz
continuation            = yes
gen_vel                 = no
comm-mode               = Linear
EOF
"$GMX" grompp -f md.mdp -c npt.gro -r npt.gro -t npt.cpt -p "$TOP" -o md.tpr \
    -maxwarn 3 > grompp_md.log 2>&1
run_stage md md.tpr md.gro "$((PROD_NS * STEPS_PER_NS_PROD))" "$DT_PROD"

echo "== production complete: $OUT =="