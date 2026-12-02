p='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/inputs/5J13.cif'
s=open(p).read()
for cd in ['GFTFRTYG','IWYDGSNK','ARAPQWELVHEAFDI','SYVLTQPPSVSVAPGQTARITCGGNNLGSKSVHWYQQKPGQAPVLVVYDDSDRPSWIPERFSGSNSGNTATLTISRGEAGDEADYYCQVWDSSSDHVVFGGGTKLTVL']:
    print(cd[:18], cd in s)
