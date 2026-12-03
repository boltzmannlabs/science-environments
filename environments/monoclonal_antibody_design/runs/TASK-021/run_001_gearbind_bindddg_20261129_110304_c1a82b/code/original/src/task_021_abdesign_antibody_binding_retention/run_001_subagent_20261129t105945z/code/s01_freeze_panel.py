#!/usr/bin/env python3
"""S1/S2: build cleaned native reference complexes and freeze the unlabeled panel.

No evaluator label values are read or written. Uses only mutant_panel_unlabeled.csv.
Output: inputs/structures/{pdb}_HV_LV.pdb (chains A=variable heavy, B=variable light, renumbered 1..n),
inputs/frozen_panel.csv (stable IDs, parent, mutation, prepared position, sequences),
inputs/freeze_manifest.json (panel hashes, score direction rule, deterministic top-10 tie rule, counts).
"""
import ast, csv, hashlib, json, os, urllib.request, datetime

ROOT = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_021_abdesign_antibody_binding_retention/run_001_subagent_20261129T105945Z"
SRC = os.path.join(ROOT, "src/task_021_abdesign_antibody_binding_retention/run_001_subagent_20261129T105945Z")
IN = os.path.join(SRC, "inputs")
ST = os.path.join(IN, "structures")
os.makedirs(ST, exist_ok=True)

PANEL = os.path.join(IN, "mutant_panel_unlabeled.csv")
AA3 = {'A':'ALA','R':'ARG','N':'ASN','D':'ASP','C':'CYS','Q':'GLN','E':'GLU','G':'GLY',
       'H':'HIS','I':'ILE','L':'LEU','K':'LYS','M':'MET','F':'PHE','P':'PRO','S':'SER',
       'T':'THR','W':'TRP','Y':'TYR','V':'VAL'}
AA1 = {v: k for k, v in AA3.items()}


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()


def fetch(pdb):
    p = os.path.join(ST, f"{pdb}.cif")
    if not os.path.exists(p) or os.path.getsize(p) < 1000:
        url = f"https://files.rcsb.org/download/{pdb}.cif"
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=120) as r: data = r.read()
        open(p, 'wb').write(data)
    return p


def parse_cif_atoms(path):
    from Bio.PDB import MMCIFParser
    from collections import defaultdict
    structure = MMCIFParser(QUIET=True).get_structure('ref', path)
    chains = defaultdict(list)
    for model in structure:
        for ch in model:
            for res in ch:
                if res.id[0] != ' ':
                    continue
                aa1 = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G',
                       'HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S',
                       'THR':'T','TRP':'W','TYR':'Y','VAL':'V'}.get(res.resname)
                if aa1 is None:
                    continue
                for atom in res:
                    if atom.element.upper() in ('H', 'D'):
                        continue
                    x, y, z = atom.coord
                    chains[ch.id].append((str(res.id[1]), res.id[2].strip() or '?', res.resname,
                                          atom.get_name(), float(x), float(y), float(z)))
    return chains


def find_chain(chains, target):
    """Find the structural chain whose residue sequence starts with target."""
    for ch, atoms in chains.items():
        seen = {}
        for resid, ic, comp, atom, x, y, z in atoms:
            key = (resid, ic)
            if key not in seen:
                aa = AA1.get(comp)
                if aa is not None:
                    seen[key] = aa
        seq = ''.join(seen[k] for k in sorted(seen, key=lambda k: (int(k[0]), k[1])))
        if seq.startswith(target):
            return ch
    raise RuntimeError(f"no structural chain starts with target {target[:20]!r}")


def write_clean(pdb, heavy_seq, light_seq, source_h, source_l, chains, out):
    """Trim to variable domain by sequence identity, renumber from 1; keep heavy atom records."""
    hchain = find_chain(chains, heavy_seq)
    lchain = find_chain(chains, light_seq)
    def seq_from(atoms):
        seen = {}
        for resid, ic, comp, atom, x, y, z in atoms:
            key = (resid, ic)
            if key not in seen:
                aa = AA1.get(comp)
                if aa is None: continue
                seen[key] = aa
        return seen
    hs, ls = seq_from(chains[hchain]), seq_from(chains[lchain])
    hseq = ''.join(hs[k] for k in sorted(hs, key=lambda k: (int(k[0]), k[1])))
    lseq = ''.join(ls[k] for k in sorted(ls, key=lambda k: (int(k[0]), k[1])))
    report = {}
    written = 0
    with open(out, 'w') as f:
        for label, target, ch, atoms in [('heavy', heavy_seq, 'A', chains[hchain]),
                                         ('light', light_seq, 'B', chains[lchain])]:
            src = hseq if label == 'heavy' else lseq
            pos = src.find(target)
            report[label] = {'structural_chain': ch, 'full_seq_len': len(src), 'target_len': len(target),
                             'target_found_at_index': pos, 'exact': src == target}
            if pos < 0:
                raise RuntimeError(f"{pdb} {label}: exact variable sequence not found in structure; first 60 src={src[:60]!r} target={target[:60]!r}")
            keys = sorted(set((resid, ic) for resid, ic, *_ in atoms), key=lambda k: (int(k[0]), k[1]))
            slices = keys[pos:pos+len(target)]
            residue_keys = []
            seen = set()
            for key in slices:
                if key in seen:
                    continue
                seen.add(key)
                residue_keys.append(key)
            keys = residue_keys
            if len(keys) != len(target) or ''.join(next((AA1.get(a[2], 'X') for a in atoms if (a[0], a[1]) == k), 'X') for k in keys) != target:
                raise RuntimeError(f"{pdb} {label}: residue-key slice mismatch: keys={len(keys)} target={len(target)}")
            for n, key in enumerate(keys, 1):
                resname = AA3[target[n-1]]
                for resid, ic, comp, atom, x, y, z in atoms:
                    if (resid, ic) == key:
                        f.write(f"ATOM  {written+1:5d} {atom:<4s}{resname} {ch}{n:4d}    "
                                f"{x:8.3f}{y:8.3f}{z:8.3f}{1.0:6.2f}{20.0:6.2f}          {atom[0]:>2s}\n")
                        written += 1
            f.write('TER\n')
        f.write('END\n')
    return report


def wt_maps():
    """Authoritative wild-type IMGT/residue maps from datasets_wt.csv (label-free columns only)."""
    p = os.path.join(IN, 'original', 'datasets_wt.csv')
    out = {}
    for r in csv.DictReader(open(p, newline='', encoding='utf-8')):
        if r.get('dataset') == 'AbDesign' and r.get('pdb_name') in ('5GGS', '6XKR'):
            out[r['pdb_name']] = {
                'positional': ast.literal_eval(r['heavy_positional_imgt_mapping']),
                'residue': ast.literal_eval(r['heavy_imgt_residue_mapping']),
                'heavy_variable': r['heavy_sequence_variable'],
                'light_variable': r['light_sequence_variable'],
            }
    return out


WT = wt_maps()
rows = list(csv.DictReader(open(PANEL, newline='', encoding='utf-8')))
frozen = []
bad = []
for r in rows:
    pdb = r['pdb_name']
    imgt_pos = r['mutation_pos_imgt_wt'] or r['mutation_pos_imgt']
    w = WT[pdb]
    hits = [int(i) for i, v in w['positional'].items() if str(v) == str(imgt_pos)]
    if len(hits) != 1:
        bad.append((r['stable_id'], 'imgt_map', imgt_pos, hits)); continue
    idx = hits[0]
    if w['heavy_variable'][idx] != r['orig_residue']:
        bad.append((r['stable_id'], 'wt_residue', idx, w['heavy_variable'][idx], r['orig_residue'])); continue
    if sum(a != b for a, b in zip(w['heavy_variable'], r['heavy_sequence_variable'])) != 1:
        bad.append((r['stable_id'], 'not_single_point_vs_wt')); continue
    frozen.append({'stable_id': r['stable_id'], 'parent_pdb': pdb, 'parent': 'pembrolizumab' if pdb=='5GGS' else 'sasanlimab',
                   'orig_residue': r['orig_residue'], 'new_residue': r['new_residue'],
                   'mutation_pos_source': r['mutation_pos'], 'mutation_pos_imgt': imgt_pos,
                   'variable_index_0based': idx, 'renumbered_position_1based': idx+1,
                   'heavy_variable_sequence': w['heavy_variable'], 'light_variable_sequence': w['light_variable'],
                   'heavy_chain_id_source': r['orig_heavy_chain_id'], 'light_chain_id_source': r['orig_light_chain_id'],
                   'preparation': 'cleaned_native_reference'})
if bad:
    raise RuntimeError(f"panel QC failures ({len(bad)}): {bad[:5]}")

frozen_path = os.path.join(IN, 'frozen_panel.csv')
with open(frozen_path, 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(frozen[0].keys()))
    w.writeheader(); w.writerows(frozen)

build_report = {}
for pdb, parent in [('5GGS','pembrolizumab'), ('6XKR','sasanlimab')]:
    rr = [r for r in frozen if r['parent_pdb'] == pdb]
    heavy_seq, light_seq = rr[0]['heavy_variable_sequence'], rr[0]['light_variable_sequence']
    cif = fetch(pdb)
    chains = parse_cif_atoms(cif)
    hchain, lchain = rr[0]['heavy_chain_id_source'], rr[0]['light_chain_id_source']
    out = os.path.join(ST, f"{pdb}_HV_LV.pdb")
    rep = write_clean(pdb, heavy_seq, light_seq, hchain, lchain, chains, out)
    build_report[pdb] = {'parent': parent, 'cif': {'path': cif, 'sha256': sha(cif)},
                         'complex': {'path': out, 'bytes': os.path.getsize(out), 'sha256': sha(out)},
                         'mapping': rep}

manifest = {
    'created_at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'panel': {'path': PANEL, 'sha256': sha(PANEL), 'rows': len(frozen),
              'counts': {'5GGS': sum(r['parent_pdb']=='5GGS' for r in frozen),
                         '6XKR': sum(r['parent_pdb']=='6XKR' for r in frozen)}},
    'frozen_panel': {'path': frozen_path, 'sha256': sha(frozen_path)},
    'structures': build_report,
    'freeze_rules': {
        'beneficial_direction': 'Higher normalized ELISA retention = better. For predicted binding dG/ddG the beneficial score orientation is HIGHER predicted retention proxy = LOWER (more negative) raw ddG. Score sign is frozen to RAW ddG and orientation applied by negating raw ddG. Sign convention of the deployed tool must be verified with a control before any label join; if the control contradicts, the frozen rule is amended prospectively.',
        'top10_rule': 'Per parent, rank mutants by oriented score descending; ties broken by stable_id ascending; take first 10. Frozen before label join.',
        'correlation_protocol': 'Pearson r and Spearman rho signed, per parent, vs same-plate parent-normalized ELISA ratio; WT excluded; scipy.stats with average-rank ties. No abs(), no relogging, no calibration.',
        'label_isolation': 'Only mutant_panel_unlabeled.csv and frozen_panel.csv were read by this stage. Evaluator-only labels.csv was never opened by this script.',
        'preparations_selected': ['cleaned_native_reference'],
        'unexecuted_preparations': {'sidechain_remodelled_mutants': 'no qualified tool at research stage',
                                    'abb2_models': 'no source-equivalent ABB2 preparation available'}
    }
}
mpath = os.path.join(IN, 'freeze_manifest.json')
with open(mpath, 'w', encoding='utf-8') as f: json.dump(manifest, f, indent=2)
print(json.dumps({'counts': manifest['panel']['counts'], 'structures': {k: v['mapping'] for k,v in build_report.items()},
                  'frozen_panel_sha256': manifest['frozen_panel']['sha256']}, indent=2))
