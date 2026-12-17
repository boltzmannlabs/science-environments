"""Fetch pinned open reference data for a run-owned CCTBX installation."""
import urllib.request,json,hashlib,tarfile,io
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
CHEM=ROOT/'tooling/annotation_env/chem_data';MON=CHEM/'geostd';MON.mkdir(parents=True,exist_ok=True)
records=[]
def fetch(url,dst):
    if dst.exists() and dst.stat().st_size>0:
        data=dst.read_bytes()
    else:
        with urllib.request.urlopen(url,timeout=60) as r:data=r.read()
        dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(data)
    records.append({'url':url,'path':str(dst.relative_to(ROOT)),'sha256':hashlib.sha256(data).hexdigest(),'bytes':len(data)})
commit='24f62e3ae2f7fb74e74104a29c4594308b02915d'
files=['COPYING','README.md','ener_lib.cif','links_and_mods.cif','list/mon_lib_list.cif']
for aa in ['ALA','ARG','ASN','ASP','CYS','GLN','GLU','GLY','HIS','ILE','LEU','LYS','MET','PHE','PRO','SER','THR','TRP','TYR','VAL']:
    files.append(aa[0].lower()+'/'+aa+'.cif')
for fn in files:fetch(f'https://raw.githubusercontent.com/MonomerLibrary/monomers/{commit}/{fn}',MON/fn)
rotcommit='76aae74c6e1f834775f8df4700c79602c6a8b9ec';url=f'https://api.github.com/repos/rlabduke/rotarama_data/tarball/{rotcommit}'
with urllib.request.urlopen(url,timeout=90) as r:data=r.read()
rot=CHEM/'rotarama_data';rot.mkdir(exist_ok=True)
with tarfile.open(fileobj=io.BytesIO(data),mode='r:gz') as tf:
    for member in tf.getmembers():
        pp=Path(member.name).parts[1:]
        if not member.isfile() or not pp:continue
        assert len(pp)==1 and '..' not in pp
        body=tf.extractfile(member).read();p=rot/pp[0];p.write_bytes(body)
        records.append({'url':url,'path':str(p.relative_to(ROOT)),'sha256':hashlib.sha256(body).hexdigest(),'bytes':len(body)})
(ROOT/'tooling/validation_reference_data_manifest.json').write_text(json.dumps({'monomer_library_commit':commit,'rotarama_commit':rotcommit,'licenses':'MonomerLibrary COPYING retained; Rotarama CC-BY-4.0 LICENSE retained','records':records},indent=2)+'\n')
print(json.dumps({'downloaded_files':len(records),'monomer_library':str(MON),'rotarama':str(rot)},indent=2))
