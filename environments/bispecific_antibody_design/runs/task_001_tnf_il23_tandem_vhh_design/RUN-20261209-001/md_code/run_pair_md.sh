#!/bin/bash
# run_pair_md.sh <pair_id> [ntomp]
# Full per-pair MD chain: prep -> EM -> NVT(100ps) -> NPT(100ps) -> 10 umbrella windows
# (0.25 nm spacing, 0.5 ns each, k=2000 kJ/mol/nm^2) -> WHAM-ready pullx files.
# Protocol basis: Bai et al. 2022 (PMC9822835): AMBER99SB-ILDN, SPC, 300 K, 2 fs,
# LINCS, PME 1.0 nm, V-rescale; reduced sampling documented in workflow.md.
set -u
PAIR="${1:?usage: run_pair_md.sh <pair_id> [ntomp]}"
NO="${2:-20}"
RUNROOT="/home/boltzmann10/new_agent_scienece_env/new_new_sci_env/environments/bispecific_antibody_design/runs/task_001_tnf_il23_tandem_vhh_design/RUN-20261209-001"
MD="$RUNROOT/md/$PAIR"
mkdir -p "$MD/prep" "$MD/windows"
GMX="$HOME/anaconda3/envs/task002_md/bin.AVX2_256/gmx"
GTOP="$HOME/anaconda3/envs/task002_md/share/gromacs/top"
PY_FIX="$HOME/anaconda3/envs/task002_md/bin/python"
PY_GEMMI="$HOME/anaconda3/envs/rl-antibody/bin/python"
export LD_PRELOAD="/usr/lib/x86_64-linux-gnu/libOpenCL.so.1"
SEED=$((42 + $(printf '%s' "$PAIR" | cksum | cut -d' ' -f1)))
NW=10
SPACING=0.25
cd "$MD" || exit 1
log(){ echo "[$(date -u '+%F %TZ')] $*" | tee -a chain.log; }
die(){ log "FATAL: $*"; exit 1; }

log "=== $PAIR start (seed=$SEED ntomp=$NO) ==="

# 1) gemmi extraction: cif -> protein-only PDB with relabeled chains
$PY_GEMMI "$RUNROOT/md_code/prep_extract.py" "$PAIR" > prep/extract.log 2>&1 || die "prep_extract"
log "extract ok"

# 2) PDBFixer repair + hydrogens + disulfide CYX naming
$PY_FIX "$RUNROOT/md_code/prep_fix.py" prep/complex_raw.pdb prep/fixed_cyx.pdb > prep/fix.log 2>&1 || die "prep_fix"
log "fix ok"

# 3) pdb2gmx (AMBER99SB-ILDN, SPC, ignore input hydrogens)
$GMX pdb2gmx -f prep/fixed_cyx.pdb -o prep/system.gro -p prep/system.top -water spc -ff amber99sb-ildn -ignh -ter < /dev/null > prep/pdb2gmx.log 2>&1 || die "pdb2gmx"
grep -qi "fatal" prep/pdb2gmx.log && die "pdb2gmx fatal in log"
PNAT=$(sed -n 2p prep/system.gro | tr -d ' ')
log "pdb2gmx ok; protein atoms=$PNAT"

# 4) box (1.5 nm padding: PBC-imaging safety for targets up to d0+2.25 nm) + solvate
$GMX editconf -f prep/system.gro -o prep/box.gro -d 1.5 -bt cubic > prep/editconf.log 2>&1 || die "editconf"
$GMX solvate -cp prep/box.gro -cs "$GTOP/spc216.gro" -o prep/solv.gro -p prep/system.top > prep/solvate.log 2>&1 || die "solvate"

# 5) EM (for genion) + genion: neutralize + 150 mM NaCl
cp "$RUNROOT/md_code/mdps/em.mdp" em.mdp
$GMX grompp -f em.mdp -c prep/solv.gro -p prep/system.top -o prep/em_solv.tpr -maxwarn 3 > prep/grompp_em_solv.log 2>&1 || die "grompp em_solv"
printf "SOL\n" | $GMX genion -s prep/em_solv.tpr -o prep/ions.gro -p prep/system.top -pname NA -nname CL -neutral -concentration 0.15 > prep/genion.log 2>&1 || die "genion"
log "genion ok"

# 6) pull index (System/PULL_A/PULL_B) + pbcatom pair
$PY_FIX "$RUNROOT/md_code/make_index_blocks.py" prep/ions.gro index.ndx pb.txt "$PNAT" > prep/index.log 2>&1 || die "make_index_blocks"
log "index ok: $(cat prep/index.log)"

# 7) Energy minimization
$GMX grompp -f em.mdp -c prep/ions.gro -p prep/system.top -o em.tpr -maxwarn 3 > grompp_em.log 2>&1 || die "grompp em"
$GMX mdrun -s em.tpr -ntmpi 1 -ntomp "$NO" -c em.gro -e em.edr -g em_run.log > em_stdout.log 2>&1 || die "EM mdrun"
grep -q "Finished mdrun" em_run.log || die "EM no finish marker"
log "EM ok"

# 8) NVT 100 ps
sed "s/SEED/$SEED/" "$RUNROOT/md_code/mdps/nvt.mdp" > nvt.mdp
$GMX grompp -f nvt.mdp -c em.gro -p prep/system.top -o nvt.tpr -maxwarn 3 > grompp_nvt.log 2>&1 || die "grompp nvt"
$GMX mdrun -s nvt.tpr -ntmpi 1 -ntomp "$NO" -c nvt.gro -e nvt.edr -g nvt_run.log > nvt_stdout.log 2>&1 || die "NVT mdrun"
grep -q "Finished mdrun" nvt_run.log || die "NVT no finish marker"
log "NVT ok"

# 9) NPT 100 ps (Parrinello-Rahman; C-rescale fallback)
if ! $GMX grompp -f "$RUNROOT/md_code/mdps/npt.mdp" -c nvt.gro -t state.cpt -p prep/system.top -o npt.tpr -maxwarn 3 > grompp_npt.log 2>&1; then
  log "NPT grompp failed with PR barostat; retrying C-rescale"
  sed "s/Parrinello-Rahman/C-rescale/" "$RUNROOT/md_code/mdps/npt.mdp" > npt_crescale.mdp
  $GMX grompp -f npt_crescale.mdp -c nvt.gro -t state.cpt -p prep/system.top -o npt.tpr -maxwarn 3 > grompp_npt.log 2>&1 || die "grompp npt (both barostats)"
fi
$GMX mdrun -s npt.tpr -ntmpi 1 -ntomp "$NO" -c npt.gro -e npt.edr -g npt_run.log > npt_stdout.log 2>&1 || die "NPT mdrun"
grep -q "Finished mdrun" npt_run.log || die "NPT no finish marker"
log "NPT ok"

# 10) make molecules whole + compute d0/targets + translate windows
$GMX trjconv -s npt.tpr -f npt.gro -o whole.gro -pbc mol > trjconv.log 2>&1 || die "trjconv whole"
$PY_FIX "$RUNROOT/md_code/translate_windows.py" whole.gro prep/chain_info.json windows/window "$NW" "$SPACING" > translate.log 2>&1 || die "translate_windows"
log "translate ok: $(grep d0= translate.log | head -1)"

# 11) umbrella windows: per-window 20 ps re-equilibration + 0.5 ns production
read PB1 PB2 < pb.txt
: > windows/done.txt
while read -r IDX DVAL; do
  sed "s/SEED/$((SEED + IDX))/" "$RUNROOT/md_code/mdps/wequil.mdp" > "windows/wequil_$IDX.mdp"
  $GMX grompp -f "windows/wequil_$IDX.mdp" -c "windows/window_${IDX}_raw.gro" -p prep/system.top -o "windows/wequil_$IDX.tpr" -maxwarn 3 > "windows/grompp_wequil_$IDX.log" 2>&1 || die "grompp wequil $IDX"
  $GMX mdrun -s "windows/wequil_$IDX.tpr" -ntmpi 1 -ntomp "$NO" -c "windows/wequil_$IDX.gro" -g "windows/wequil_$IDX.log" > "windows/wequil_${IDX}_stdout.log" 2>&1 || die "wequil mdrun $IDX"
  sed -e "s/INIT/$DVAL/" -e "s/PB1/$PB1/" -e "s/PB2/$PB2/" "$RUNROOT/md_code/mdps/window.mdp" > "windows/window_$IDX.mdp"
  $GMX grompp -f "windows/window_$IDX.mdp" -c "windows/wequil_$IDX.gro" -t state.cpt -p prep/system.top -o "windows/prod_$IDX.tpr" -maxwarn 3 > "windows/grompp_prod_$IDX.log" 2>&1 || die "grompp window $IDX"
  $GMX mdrun -s "windows/prod_$IDX.tpr" -ntmpi 1 -ntomp "$NO" -px "windows/pullx_$IDX.xvg" -c "windows/prod_$IDX.gro" -e "windows/prod_$IDX.edr" -g "windows/prod_$IDX.log" > "windows/prod_${IDX}_stdout.log" 2>&1 || die "prod mdrun $IDX"
  grep -q "Finished mdrun" "windows/prod_$IDX.log" || die "window $IDX no finish marker"
  echo "$IDX $DVAL done $(date -u '+%F %TZ')" >> windows/done.txt
  log "window $IDX done (init=$DVAL)"
done < windows/window_targets.txt

log "=== $PAIR ALL DONE ==="