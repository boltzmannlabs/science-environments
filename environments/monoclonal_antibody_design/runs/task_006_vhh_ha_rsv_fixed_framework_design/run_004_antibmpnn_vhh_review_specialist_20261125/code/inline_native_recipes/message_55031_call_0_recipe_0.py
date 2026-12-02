from sci_tools import terminal
run = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2"
hum = f"{run}/evaluation/native/humanness"
cmd = f"""
mkdir -p {hum}
cp {run}/evaluation/candidates/all_candidate_sequences.fasta {hum}/all_candidates.fa
cd {hum} && timeout 600 env PYTHONPATH=/home/boltzmann10/NAGAJYOTHI/rl_tools_version2_real/external/BioPhi /home/boltzmann10/anaconda3/envs/rl_biophi/bin/biophi oasis all_candidates.fa --output oasis_full.xlsx --oasis-db /home/boltzmann10/.sci/cache/scratch/OASis_9mers_v1.db --min-percent-subjects 10 2>&1 | tail -12;
echo "=== output ==="; ls -la {hum}/oasis_full.xlsx;
/home/boltzmann10/anaconda3/bin/python - <<'PY'
import openpyxl
wb=openpyxl.load_workbook('{hum}/oasis_full.xlsx')
print('sheets',[ws.title for ws in wb.worksheets])
ws=wb['Overview']
print('rows',ws.max_row)
hdr=[c.value for c in ws[1]]
print('cols',hdr[:12])
PY
"""
out = terminal(cmd, timeout=700)
print(out["output"][:5000])
