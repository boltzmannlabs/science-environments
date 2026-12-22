"""Download GSE109439 public GEO expression/metadata files without the 2.1 GB bigWig TAR."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
import requests, re, gzip
OUT=Path(__file__).parent
BASE='https://ftp.ncbi.nlm.nih.gov/geo/series/GSE109nnn/GSE109439/'
S=requests.Session()
def fetch(url,dst):
    if dst.exists() and dst.stat().st_size>100: return str(dst)
    r=S.get(url,timeout=180);r.raise_for_status()
    temp=dst.with_suffix(dst.suffix+'.part'); temp.write_bytes(r.content); temp.replace(dst)
    return f'{dst.name}: {len(r.content)} bytes'
for p in ['matrix/GSE109439_series_matrix.txt.gz','suppl/filelist.txt']:
    dst=OUT/Path(p).name
    print(fetch(BASE+p,dst),flush=True)
filelist=(OUT/'filelist.txt').read_text()
names=re.findall(r'^File\t(GSM\d+_[^\t]+\.gene\.mmseq\.txt\.gz)\t',filelist,re.M)
assert len(names)==16, f'{len(names)} expression files found'
def one(n):
    gsm=n.split('_')[0]
    u=f'https://ftp.ncbi.nlm.nih.gov/geo/samples/GSM2942nnn/{gsm}/suppl/{n}'
    result=fetch(u,OUT/n)
    with gzip.open(OUT/n,'rb') as f:
        assert f.readline().startswith(b'# Mapped fragments:')
        assert b'feature_id\tlog_mu' in f.readline()
    return result
with ThreadPoolExecutor(max_workers=4) as pool:
    for fut in as_completed([pool.submit(one,n) for n in names]):
        print(fut.result(),flush=True)
print('Verified 16 sample files',flush=True)
