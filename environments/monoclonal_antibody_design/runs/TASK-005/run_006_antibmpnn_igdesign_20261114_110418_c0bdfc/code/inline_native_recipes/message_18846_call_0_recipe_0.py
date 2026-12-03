import csv, json
fa="antibmpnn_artifacts/model_output/seqs/6af89b4ed29658acc304eef4_AntiBMPNN - 20261114-173302Z - f10b85|antibmpnn_020|N-0.0|T-0.1.fa"
raw=open(fa).read()
print(repr(raw[:300]))
print("...")
print(repr(raw[-400:]))
