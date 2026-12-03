from sci_tools import terminal
# Check which .done markers are valid vs MSA-error
r = terminal("""
cd /home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/runs_w2/boltz2_predictions
for f in *.done; do
  CID="${f%.done}"
  LOG="${CID}.boltz.log"
  # Check if the boltz run actually produced a structure
  if [ -f "$LOG" ] && grep -q "Missing MSA" "$LOG"; then
    echo "MSA_ERROR: $CID"
  elif ls "${CID}.boltz/boltz_results_""${CID}"/*.cif 2>/dev/null | head -1 | grep -q .; then
    echo "VALID: $CID"
  else
    echo "NO_CIF: $CID"
  fi
done
""", timeout=30)
print(r["output"][:6000])
