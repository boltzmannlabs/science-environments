from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
OUT=f"{ROOT}/runs_w2/boltz2_predictions"
r = terminal(f"""
echo '=== counts ==='
echo -n 'done markers: '; ls {OUT}/*.done 2>/dev/null | wc -l
echo -n 'boltz dirs: '; ls -d {OUT}/*.boltz 2>/dev/null | wc -l
echo -n 'cif files: '; find {OUT} -name '*.cif' | wc -l
echo -n 'pdb files: '; find {OUT} -name '*.pdb' | wc -l
echo -n 'confidence json: '; find {OUT} -iname '*confidence*' | wc -l
echo -n 'logs with Missing MSA: '; grep -rl 'Missing MSA' {OUT}/*.boltz.log 2>/dev/null | wc -l
echo -n 'logs with Generating MSA: '; grep -rl 'Generating MSA' {OUT}/*.boltz.log 2>/dev/null | wc -l
echo -n 'logs with Writing predictions: '; grep -rl 'Writing' {OUT}/*.boltz.log 2>/dev/null | wc -l
echo '=== sample cif paths ==='; find {OUT} -name '*.cif' | head -6
echo '=== per pilot cif ==='
for CID in 2q8b_H_L_A 2r0l_H_L_A 2xwt_A_B_C; do echo -n "$CID: "; find {OUT}/$CID.boltz -name '*.cif' 2>/dev/null | wc -l; done
""", timeout=60)
print(r["output"][:4000])
