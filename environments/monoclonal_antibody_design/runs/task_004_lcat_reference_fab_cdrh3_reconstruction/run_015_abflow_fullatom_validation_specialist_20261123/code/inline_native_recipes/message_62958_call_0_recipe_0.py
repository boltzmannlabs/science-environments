# WF4-B qualification: AbFlow co-design checkpoint (struct_only=False) is the same generator used in run_001,
# which is a preserved prior run. Re-running it would be a renamed duplicate (explicitly forbidden).
# The scout listed agcdr_diff WITH A COMPLETE PLACEHOLDER H3 (different input from gap retry 6b056214) + AntiBMPNN
# as a distinct same-objective alternative. Qualify: does agcdr_diff regenerate H3 when H3 IS present?
# Prior unmasked-input agcdr run (6b00221d4eb6cc87f0e21dff) showed H3 passthrough AAR 1.0 -> tool never redesigns H3
# (CDR set was H1/H2 + light). So agcdr cannot generate H3 regardless of input -> NOT qualified.
# Remaining distinct route: AbFlow co-design generate.py with the LEAKAGE-FREE GLY-BRIDGE complex as input
# (run_001 used the native-derived dataset input; using the non-native bridge complex is a different conditioning
# hypothesis), producing NEW H3 sequences+structures. Check generate.py accepts an arbitrary JSONL test set.
import subprocess
r=subprocess.run(['grep','-n','add_argument','/home/boltzmann10/lcat_task004/AbFlow/generate.py'],capture_output=True,text=True)
print(r.stdout[:1200])
