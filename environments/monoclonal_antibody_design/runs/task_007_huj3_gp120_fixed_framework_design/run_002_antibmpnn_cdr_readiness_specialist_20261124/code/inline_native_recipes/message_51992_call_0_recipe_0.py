src = open("/home/boltzmann10/anaconda3/envs/struct-filter/lib/python3.10/site-packages/boltz/data/parse/fasta.py").read()
i = src.find("Invalid entity type")
print(src[max(0,i-1200):i+300])
