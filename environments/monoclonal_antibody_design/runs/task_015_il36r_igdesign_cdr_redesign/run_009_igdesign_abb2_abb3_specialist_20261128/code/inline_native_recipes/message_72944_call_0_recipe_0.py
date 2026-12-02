from pathlib import Path
ROOT=Path('src/code/eval_abb2_scrmsd.py').resolve().parent.parent
print('ROOT',ROOT,'exists 6u6u',(ROOT/'src/inputs/6u6u.pdb').exists())
print('phase 6u6u',Path('src/inputs/6u6u.pdb').exists())
