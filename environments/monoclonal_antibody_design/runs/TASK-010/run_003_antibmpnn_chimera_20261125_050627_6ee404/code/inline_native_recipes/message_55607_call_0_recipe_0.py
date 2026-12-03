from sci_tools import terminal
OUT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/runs_w2/boltz2_predictions"
r = terminal(f"""
# Retire each invalid .done by basename (correct path), only those with no real .cif
N=0
for f in {OUT}/*.done; do
  [ -e "$f" ] || continue
  base=$(basename "$f" .done)
  if [ -z "$(find {OUT}/$base.boltz -name '*.cif' 2>/dev/null | head -1)" ]; then
    mv -f "$f" "{OUT}/${{base}}.invalid_done" && N=$((N+1))
  fi
done
echo "actually retired: $N" | tee -a {OUT}/reconciliation.log
echo "correction: prior 'retired_invalid_markers n=75' line was a logging error (mv destination doubled OUT path); markers remained until this corrective pass" | tee -a {OUT}/reconciliation.log
""", timeout=60)
print(r["output"][:1000])
