import hashlib
atoms = [l for l in open('stage/5i5k_HLB.pdb') if l.startswith('ATOM')]
data = ''.join(atoms) + 'TER\nEND\n'
h = hashlib.sha256(data.encode()).hexdigest()
print('reconstructed atom-only sha256:', h)
print('matches upload receipt a5cac42b...:', h == 'a5cac42ba2d8afc6287e557d08e2cef1145c14291654dcc8eae950e785a0f168')
if h == 'a5cac42ba2d8afc6287e557d08e2cef1145c14291654dcc8eae950e785a0f168':
    open('stage/5i5k_HLB_uploaded_antibmpnn.pdb','w').write(data)
    print('archived exact uploaded bytes')
