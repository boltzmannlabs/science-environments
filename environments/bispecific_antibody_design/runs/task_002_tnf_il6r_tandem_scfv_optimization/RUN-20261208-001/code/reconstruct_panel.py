#!/usr/bin/env python3
"""Reconstruct the 8 source architectures (Codes #1-#8) of Heravi et al. 2025
(Applicable Microbiology, doi:10.1007/s00253-025-13596-x, PMC12511189).

Architecture mapping (transcribed from main Fig. 1 schematic + ESM Fig. S5
nucleotide-sequence legend for Code #1):

  every construct: M ... start; Ada = adalimumab (anti-TNF) variable domains,
  Toci = tocilizumab (anti-IL-6R) variable domains; Ada arm first, Toci arm
  second; inter-arm linker = G4S in all 8; intra-Ada linker = (G4S)3 in all 8;
  intra-Toci linker = (G2S)4 in all 8; single His-tag, C-terminal in odd codes,
  N-terminal (after M) in even codes.

  Code #1: M-AdaVL-(G4S)3-AdaVH-G4S-TociVH-(G2S)4-TociVL-H6
  Code #2: M-H6-AdaVL-(G4S)3-AdaVH-G4S-TociVH-(G2S)4-TociVL
  Code #3: M-AdaVH-(G4S)3-AdaVL-G4S-TociVH-(G2S)4-TociVL-H6
  Code #4: M-H6-AdaVH-(G4S)3-AdaVL-G4S-TociVH-(G2S)4-TociVL
  Code #5: M-AdaVL-(G4S)3-AdaVH-G4S-TociVL-(G2S)4-TociVH-H6
  Code #6: M-H6-AdaVL-(G4S)3-AdaVH-G4S-TociVL-(G2S)4-TociVH
  Code #7: M-AdaVH-(G4S)3-AdaVL-G4S-TociVL-(G2S)4-TociVH-H6
  Code #8: M-H6-AdaVH-(G4S)3-AdaVL-G4S-TociVL-(G2S)4-TociVH

Parental variable domains are extracted from the crystal chains used by the
source study: 3WD5 chain H/L (adalimumab Fab/TNF-alpha) and 8J6F chain H/L
(tocilizumab Fab/IL-6R). VH ends at the Kabat J-terminus ...LVTVSS; VL ends
at ...GQGTKVEIK.

Verification gate: reconstructed sequences are checked against the published
ProtParam values in ESM Table S5 (instability index for all 8 codes; GRAVY and
aliphatic index for Code #1) computed with the same Guruprasad/ProtParam
methodology (Biopython ProteinAnalysis).
"""
import json
import re
import sys

THREE_A = "AAA"
AA3to1 = {
    'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G',
    'HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S',
    'THR':'T','TRP':'W','TYR':'Y','VAL':'V','SEC':'U','PYL':'O'
}


def pdb_chain_seq(path, chain):
    """Extract one-letter sequence of a PDB chain in residue order (ATOM records)."""
    res = {}
    order = []
    with open(path) as fh:
        for line in fh:
            if line.startswith('ATOM'):
                altloc = line[16]
                if altloc not in (' ', 'A'):
                    continue
                name = line[12:16].strip()
                resn = line[17:20].strip()
                resi = line[22:27].strip()
                if line[21] != chain:
                    continue
                key = resi
                if key not in res:
                    res[key] = {}
                    order.append(key)
                res[key][name] = resn
    seq = []
    mapping = []
    for key in order:
        # take CA if present else first backbone atom
        names = res[key]
        resn = names.get('CA') or next(iter(names.values()))
        aa = AA3to1.get(resn)
        if aa is None:
            continue
        seq.append(aa)
        mapping.append(key)
    return ''.join(seq), mapping


def main():
    inp = sys.argv[1] if len(sys.argv) > 1 else 'inputs'
    out = sys.argv[2] if len(sys.argv) > 2 else '.'
    ada_h, ada_h_map = pdb_chain_seq(f'{inp}/3wd5.pdb', 'H')
    ada_l, ada_l_map = pdb_chain_seq(f'{inp}/3wd5.pdb', 'L')
    toc_h, toc_h_map = pdb_chain_seq(f'{inp}/8j6f.pdb', 'H')
    toc_l, toc_l_map = pdb_chain_seq(f'{inp}/8j6f.pdb', 'L')

    def cut_vh(seq):
        # end at the first 'SS' after the conserved WGQG (…LVTVSS / …SLVTVSS)
        w = seq.find('WGQG')
        assert w > 0, 'VH WGQG motif not found'
        e = seq.find('SS', w + 4)
        assert 0 < e - w <= 12, 'VH J-terminus not found'
        return seq[:e + 2]

    def cut_vl(seq):
        e = seq.find('GQGTKVEIK')
        assert e > 0
        return seq[:e + 9]

    ada_vh = cut_vh(ada_h)
    ada_vl = cut_vl(ada_l)
    toc_vh = cut_vh(toc_h)
    toc_vl = cut_vl(toc_l)

    L_ADA = '(G4S)3'
    L_TOCI = '(G2S)4'
    L_INT = 'G4S'
    H6 = 'HHHHHH'
    g4s3 = 'GGGS' * 3
    g2s4 = 'GGS' * 4
    g4s = 'GGGS'

    dom = {'AdaVL': ada_vl, 'AdaVH': ada_vh, 'TociVH': toc_vh, 'TociVL': toc_vl}
    arch = {
        1: ['M', 'AdaVL', g4s3, 'AdaVH', g4s, 'TociVH', g2s4, 'TociVL', H6],
        2: ['M', H6, 'AdaVL', g4s3, 'AdaVH', g4s, 'TociVH', g2s4, 'TociVL'],
        3: ['M', 'AdaVH', g4s3, 'AdaVL', g4s, 'TociVH', g2s4, 'TociVL', H6],
        4: ['M', H6, 'AdaVH', g4s3, 'AdaVL', g4s, 'TociVH', g2s4, 'TociVL'],
        5: ['M', 'AdaVL', g4s3, 'AdaVH', g4s, 'TociVL', g2s4, 'TociVH', H6],
        6: ['M', H6, 'AdaVL', g4s3, 'AdaVH', g4s, 'TociVL', g2s4, 'TociVH'],
        7: ['M', 'AdaVH', g4s3, 'AdaVL', g4s, 'TociVL', g2s4, 'TociVH', H6],
        8: ['M', H6, 'AdaVH', g4s3, 'AdaVL', g4s, 'TociVL', g2s4, 'TociVH'],
    }
    seqs = {}
    parts = {}
    for code, plan in arch.items():
        s = ''
        p = []
        for item in plan:
            if item in dom:
                s += dom[item]
                p.append({'part': item, 'len': len(dom[item])})
            else:
                s += item
                label = {'M': 'Met', 'H6': 'His6', g4s3: '(G4S)3', g2s4: '(G2S)4', g4s: 'G4S'}.get(item, item)
                p.append({'part': label, 'len': len(item)})
        seqs[code] = s
        parts[code] = p

    # ---- verification against published ESM Table S5 (ProtParam) ----
    from Bio.SeqUtils.ProtParam import ProteinAnalysis

    def aliphatic_index(seq):
        # Ikai 1980 / ExPASy ProtParam: X(Ala) + 2.9*X(Val) + 3.9*(X(Ile)+X(Leu)), mole %
        n = len(seq)
        xala = seq.count('A') / n * 100
        xval = seq.count('V') / n * 100
        xil = seq.count('I') / n * 100
        xleu = seq.count('L') / n * 100
        return xala + 2.9 * xval + 3.9 * (xil + xleu)

    published = {
        1: {'instability': 41.91, 'aliphatic': 67.21, 'gravy': -0.344},
        2: {'instability': 43.06}, 3: {'instability': 41.53},
        4: {'instability': 42.67}, 5: {'instability': 41.36},
        6: {'instability': 42.50}, 7: {'instability': 40.97},
        8: {'instability': 42.12},
    }
    report = {'domains': {
        'AdaVH': {'seq': ada_vh, 'len': len(ada_vh), 'starts': ada_vh[:12], 'ends': ada_vh[-12:]},
        'AdaVL': {'seq': ada_vl, 'len': len(ada_vl), 'starts': ada_vl[:12], 'ends': ada_vl[-12:]},
        'TociVH': {'seq': toc_vh, 'len': len(toc_vh), 'starts': toc_vh[:12], 'ends': toc_vh[-12:]},
        'TociVL': {'seq': toc_vl, 'len': len(toc_vl), 'starts': toc_vl[:12], 'ends': toc_vl[-12:]},
    }, 'constructs': {}}
    all_ok = True
    for code, s in seqs.items():
        pa = ProteinAnalysis(s)
        calc = {'length': len(s), 'instability': round(pa.instability_index(), 2),
                'gravy': round(pa.gravy(), 3), 'aliphatic': round(aliphatic_index(s), 2),
                'mw_kda': round(pa.molecular_weight() / 1000.0, 2)}
        pub = published[code]
        ok_inst = abs(calc['instability'] - pub['instability']) < 0.02
        ok = ok_inst
        if code == 1:
            ok = ok and abs(calc['gravy'] - pub['gravy']) < 0.002 and abs(calc['aliphatic'] - pub['aliphatic']) < 0.02
        all_ok = all_ok and ok
        report['constructs'][code] = {'sequence': s, 'parts': parts[code], 'computed': calc,
                                      'published': pub, 'match': ok, 'match_instability': ok_inst}
    report['all_match_published_table_S5'] = all_ok
    with open(f'{out}/panel_sequences.json', 'w') as fh:
        json.dump(report, fh, indent=1)
    with open(f'{out}/panel_sequences.fasta', 'w') as fh:
        for code, s in seqs.items():
            fh.write(f'>Code#{code} len={len(s)}\n{s}\n')
    print(json.dumps({c: {'len': report['constructs'][c]['computed']['length'],
                          'inst_calc': report['constructs'][c]['computed']['instability'],
                          'inst_pub': published[c]['instability'],
                          'match': report['constructs'][c]['match']} for c in seqs}, indent=1))
    print('ALL_MATCH:', all_ok)


if __name__ == '__main__':
    main()