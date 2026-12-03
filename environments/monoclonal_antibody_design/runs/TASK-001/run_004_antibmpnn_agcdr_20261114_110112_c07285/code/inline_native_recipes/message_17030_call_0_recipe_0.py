import zipfile, json
z = zipfile.ZipFile("outputs.zip")
names = z.namelist()
# find confidence / metadata files
for n in names:
    if ("prediction" in n or "eval" in n or "metric" in n or "confidence" in n or n.endswith(".json")) and not n.endswith("/"):
        print(n, z.getinfo(n).file_size)
