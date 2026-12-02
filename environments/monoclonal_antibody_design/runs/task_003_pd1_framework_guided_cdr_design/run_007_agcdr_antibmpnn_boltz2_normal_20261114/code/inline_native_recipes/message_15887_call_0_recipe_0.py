import re, html
raw = open('pmc.html', encoding='utf-8', errors='ignore').read()
tables = re.findall(r'<table.*?</table>', raw, flags=re.S)
print('n_tables:', len(tables))
for i, t in enumerate(tables):
    rows = re.findall(r'<tr.*?</tr>', t, flags=re.S)
    first = re.sub(r'<[^>]+>', ' | ', rows[0]) if rows else ''
    if 'Region' in first or 'Sequence' in first:
        print(f'== table {i} ({len(rows)} rows) ==')
        for r in rows:
            cells = re.findall(r'<t[dh].*?</t[dh]>', r, flags=re.S)
            vals = [html.unescape(re.sub(r'<[^>]+>', '', c)).strip() for c in cells]
            print(' || '.join(vals))
