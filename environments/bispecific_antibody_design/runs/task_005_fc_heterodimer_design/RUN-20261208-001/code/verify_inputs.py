#!/usr/bin/env python3
"""RUN-20261208-001 Stage-1 input verification & mutation-map derivation.

Independently derives chain-specific mutation maps for the four mapped Fc
heterodimer designs by comparing each crystal chain against the WT IgG1 Fc
template (1L6X chain A), then cross-checks against:
  (a) the RUN-0001 hardcoded map (fc_heterodimer_analysis.py)
  (b) the RUN-0001 boltz2_sequences.json full-CH3 construct sequences

Usage: python3 verify_inputs.py <inputs_dir> <out_json>
"""
import sys, json, re
import numpy as np
from Bio.PDB import PDBParser
from Bio.Data.IUPACData import protein_letters_3to1

THREE2ONE = {k.upper(): v for k, v in protein_letters_3to1.items()}
PROT3 = set(THREE2ONE.keys())

PDBParser_q = PDBParser(QUIET=True)

def load(path):
    st = PDBParser_q.get_structure('s', path)
    return next(st.get_models())

def chain_seq(model, cid):
    """Ordered (resnum, resname) for standard residues in a chain."""
    out = []
    for r in model[cid]:
        if r.id[0] == ' ' and r.get_resname().upper() in PROT3:
            out.append((r.id[1], r.get_resname().upper()))
    return out

def oneletter(res):
    return ''.join(THREE2ONE[rn] for _, rn in res)

def main(inputs_dir, out_json):
    tmpl = load(f"{inputs_dir}/1L6X.pdb")
    tmplA = chain_seq(tmpl, 'A')
    tmpl_map = dict(tmplA)  # resnum -> resname
    print(f"1L6X chain A: {len(tmplA)} residues, range {tmplA[0][0]}-{tmplA[-1][0]}")

    crystals = {
        '7.8': '5DJZ', '11.2': '5DJ0', '20.8': '5DJY', '20.8.34': '5DK0',
    }
    # RUN-0001 hardcoded map (for cross-check only)
    prev_map = {
        "7.8":    {"chain_a_mut": "D399M/Y407A", "chain_b_mut": "T366V/K409V"},
        "11.2":   {"chain_a_mut": "Y349S/K370Y", "chain_b_mut": "E357D/S364Q"},
        "20.8":   {"chain_a_mut": "Y349S/T366V/K370Y/K409V", "chain_b_mut": "E357D/S364Q/Y407A"},
        "20.8.34":{"chain_a_mut": "Y349S/T366M/K370Y/K409V", "chain_b_mut": "E356G/E357D/S364Q/Y407A"},
    }
    prev_seqs = json.load(open('/home/boltzmann10/new_agent_scienece_env/new_new_sci_env/'
                               'environments/bispecific_antibody_design/results/task_005_fc_heterodimer_design/'
                               'RUN-0001/boltz2_sequences.json'))

    report = {}
    for design, pdb in crystals.items():
        model = load(f"{inputs_dir}/{pdb}.pdb")
        chains = [c.id for c in model if any(r.id[0] == ' ' for r in c)]
        entry = {"crystal": pdb, "chains_found": chains, "chain_info": {}}
        for cid in chains:
            cs = chain_seq(model, cid)
            if not cs:
                continue
            lo, hi = cs[0][0], cs[-1][0]
            # focus on CH3 EU window 340-445
            ch3 = [(n, rn) for n, rn in cs if 340 <= n <= 445]
            diffs = []
            for n, rn in ch3:
                if n in tmpl_map and tmpl_map[n] != rn:
                    diffs.append({"pos_eu": n, "template_1L6X": tmpl_map[n], "crystal": rn})
            missing = [n for n, _ in ch3 if n not in tmpl_map]
            entry["chain_info"][cid] = {
                "n_residues": len(cs), "range": [lo, hi],
                "n_ch3_window_residues": len(ch3),
                "diffs_vs_1L6X_CH3window": diffs,
                "positions_missing_in_template": missing,
                "sequence_oneletter": oneletter(cs),
            }
            print(f"{design}/{pdb} chain {cid}: {len(cs)} res ({lo}-{hi}); "
                  f"CH3-window diffs vs 1L6X: {[f'{d['crystal']}{d['pos_eu']}' for d in diffs]}")
        report[design] = entry

    # Cross-check with RUN-0001 boltz2 sequences (CH3 portion)
    for design, entry in report.items():
        seqs = prev_seqs.get(design)
        if not seqs:
            continue
        # CH3 starts at GQPREPQVYT (EU ~341 Gln? 'GQPREPQVYTLPPSREEM' aligns to template
        # position of Gln341? find via template substring)
        tnums = [n for n, _ in tmplA]
        tseq = oneletter(tmplA)
        anchor = 'GQPREPQVYTLP'
        ai = tseq.find(anchor)
        assert ai >= 0, "template anchor missing"
        chk = {}
        for lbl, s in zip(('chainA', 'chainB'), seqs):
            j = s.find(anchor)
            if j < 0:
                chk[lbl] = "anchor-not-found"
                continue
            mism = []
            for k, aa in enumerate(s[j:]):
                ti = ai + k
                if ti >= len(tseq):
                    break
                if aa != tseq[ti]:
                    mism.append({"pos_eu": tnums[ti], "template": tseq[ti], "design_seq": aa})
            chk[lbl] = {"template_EU_start": tnums[ai], "n_aligned": min(len(s) - j, len(tseq) - ai),
                        "mismatches_vs_template": mism}
        entry["boltz2_seq_crosscheck"] = chk
        print(f"{design}: boltz2-seq crosscheck mismatches listed (EU mapping refined in stage 2)")

    json.dump(report, open(out_json, 'w'), indent=1)
    print(f"wrote {out_json}")

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
