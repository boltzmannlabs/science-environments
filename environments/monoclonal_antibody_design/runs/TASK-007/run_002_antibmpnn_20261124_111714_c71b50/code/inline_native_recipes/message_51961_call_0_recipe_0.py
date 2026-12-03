# FASTA record id must be a plain A-Za-z0-9 (no underscores apparently). Check the parser rule.
import re
src = open("/home/boltzmann10/anaconda3/envs/struct-filter/lib/python3.10/site-packages/boltz/data/parse/fasta.py").read()
i = src.find("Invalid record id")
print(src[max(0,i-600):i+200])
