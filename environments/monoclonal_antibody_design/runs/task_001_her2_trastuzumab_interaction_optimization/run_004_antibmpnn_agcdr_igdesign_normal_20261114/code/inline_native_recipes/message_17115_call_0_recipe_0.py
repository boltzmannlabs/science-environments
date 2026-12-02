import zipfile
z = zipfile.ZipFile("outputs.zip")
names = z.namelist()
print(len(names), "members")
for n in names[:20]: print(" ", n, z.getinfo(n).file_size)
zp = zipfile.ZipFile("pdbs_outputs.zip")
print("pdbs:", zp.namelist())
import csv, io
print("--- paths.csv ---")
print(open("paths.csv").read()[:800])
