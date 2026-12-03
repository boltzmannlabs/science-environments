# The protein "id" from the fasta is used as chain name. KeyError 'huJ3p' means the chain dict got a different name.
# Maybe the yaml path expects a specific schema and our fasta path goes through parse_fasta -> to yaml -> parse_boltz_schema.
# Look at what parse_fasta returns / how main.py handles it — maybe it writes a yaml with name truncated?
src = open("/home/boltzmann10/anaconda3/envs/struct-filter/lib/python3.10/site-packages/boltz/data/parse/fasta.py").read()
i = src.find("def parse_fasta")
j = src.find("parse_boltz_schema")
print(src[j-500:j+200] if j > 0 else "no direct call")
# check the tail of parse_fasta
k = src.find("return")
print(src[-800:])
