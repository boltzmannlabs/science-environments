import csv
rows = list(csv.reader(open("/home/boltzmann10/.sci/workspace/outputs/output-7.csv")))
print("header:", rows[0])
for r in rows[1:]:
    seq, val = r[1], r[2]
    # position 58 in 1-based seq
    print("row id", r[0], "| pos58:", seq[57], "| DDG:", val, "| seq len:", len(seq))