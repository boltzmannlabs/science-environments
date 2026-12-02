import json, os, re, urllib.request
key = re.search(r'[A-Za-z0-9_-]{64}', open('/home/boltzmann10/.sci/profiles/monoclonal_antibody_design_tools/.env').read()).group(0)
for tag in ['rfab', 'antibmpnn']:
    d = json.load(open(f'/home/boltzmann10/.sci/cache/scratch/task002/{tag}_raw/result.json'))
    od = d.get('OutputData') or {}
    print(f'== {tag}: OutputData keys {list(od.keys())}')
    outdir = f'/home/boltzmann10/.sci/cache/scratch/task002/{tag}_raw'
    for k, v in od.items():
        if isinstance(v, dict) and 'download_link' in v:
            link = v['download_link']
            link = link[0] if isinstance(link, list) else link
            try:
                req = urllib.request.Request(link)
                with urllib.request.urlopen(req, timeout=120) as resp:
                    data = resp.read()
                head = data[:4]
                ext = '.zip' if head[:2] == b'PK' else ('.csv' if b',' in data[:3000] else '.bin')
                fn = f'{outdir}/{k}{ext}'
                open(fn, 'wb').write(data)
                print(f'   {k}: {len(data)} bytes -> {fn}')
            except Exception as e:
                print(f'   {k}: FAILED {e}')
        else:
            print(f'   {k}: {str(v)[:150]}')
