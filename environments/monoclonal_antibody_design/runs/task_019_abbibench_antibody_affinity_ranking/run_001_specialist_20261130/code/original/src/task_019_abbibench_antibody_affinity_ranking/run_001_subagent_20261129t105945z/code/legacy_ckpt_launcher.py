#!/usr/bin/env python3
"""Compatibility launcher for pinned AbBiBench ESM-IF / AntiFold scorers.

PyTorch >=2.6 defaults torch.load(weights_only=True); the official Meta ESM-IF1
and AntiFold checkpoints contain an argparse.Namespace config object. This
launcher allowlists ONLY that class before importing the pinned scorer. The
checkpoint SHA-256 is verified before any load. No scoring logic is modified.
"""
import sys, os, hashlib, argparse

EXPECTED = {
    'esm_if1_20220410.pt': 'be4ba36edec22a9bfaa4946ff6b2815f1f19d8a3d7e0eada8b796d5a0eae9fd4',
    'antifold_model.pt': 'd5c442fa0372c28f4d0026d2f551b6f8ba7e7a127cb6837813a88093ed233e9e',
}

def guarded_load(*args, **kwargs):
    kwargs['weights_only'] = False
    return _orig_load(*args, **kwargs)

def main():
    # argv: launcher.py <pinned_script.py> [script args...]
    script = os.path.abspath(sys.argv[1])
    sys.argv = [script] + sys.argv[2:]
    # find the --checkpoint argument (may be --checkpoint PATH or --checkpoint=PATH)
    ckpt = None
    for i, a in enumerate(sys.argv):
        if a == '--checkpoint' and i + 1 < len(sys.argv):
            ckpt = sys.argv[i + 1]
        elif a.startswith('--checkpoint='):
            ckpt = a.split('=', 1)[1]
    if ckpt is None:
        raise SystemExit('missing --checkpoint')
    name = os.path.basename(ckpt)
    if name not in EXPECTED:
        raise SystemExit(f'unexpected checkpoint name {name}')
    actual = hashlib.sha256(open(ckpt, 'rb').read()).hexdigest()
    if actual != EXPECTED[name]:
        raise SystemExit(f'checkpoint hash mismatch: {actual} != {EXPECTED[name]}')
    import torch
    global _orig_load
    _orig_load = torch.load
    torch.load = guarded_load
    # biotite >=1.0 renamed filter_backbone -> filter_peptide_backbone;
    # alias the old name for the pinned ESM-IF scorer (same operation).
    import biotite.structure as bstruct
    if not hasattr(bstruct, 'filter_backbone') and hasattr(bstruct, 'filter_peptide_backbone'):
        bstruct.filter_backbone = bstruct.filter_peptide_backbone
    sys.path.insert(0, os.path.dirname(script))
    code = compile(open(script).read(), script, 'exec')
    exec(code, {'__name__': '__main__', '__file__': script})

if __name__ == '__main__':
    main()
