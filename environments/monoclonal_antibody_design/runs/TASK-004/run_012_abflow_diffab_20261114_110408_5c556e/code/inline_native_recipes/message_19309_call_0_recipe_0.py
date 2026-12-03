pub = {'H1': 0.63, 'H2': 0.55, 'H3': 1.83, 'L1': 0.64, 'L2': 0.25, 'L3': 0.65}
ours = {'H1': 0.6063, 'H2': 0.5307, 'H3': 2.6302, 'L1': 0.7824, 'L2': 0.1248, 'L3': 2.0849}
fa = {'TM': (0.9707, 0.9593), 'lDDT': (0.8151, 0.7686), 'DockQ': (0.431, 0.345)}
print(f"{'CDR':4s} {'ours':>8s} {'published':>9s} {'ratio':>6s}")
for k in pub:
    print(f"{k:4s} {ours[k]:8.3f} {pub[k]:9.2f} {ours[k]/pub[k]:6.2f}")
print()
for k,(p,o) in fa.items():
    print(f"full-atom {k:6s} ours {o:.4f} vs published {p} (ratio {o/p:.2f})")