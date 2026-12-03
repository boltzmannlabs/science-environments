# demonstrate the solver bug: L(r)=2 r asin(c/(2r)) is DECREASING in r for fixed chord
import math
c=5.78
for r in [3.0,5.0,10.0,20.0,100.0]:
    L=2*r*math.asin(min(1,c/(2*r)))
    print(f"r={r:7.1f} L={L:8.2f}")
print("arc_len target 76.0 -> r must be large (~12+)")
# solve directly: L=2 r asin(c/2r); for r>>c, L≈c... wait that's wrong: for large r the arc approaches the chord (5.78), for small r (just above c/2) the arc approaches pi*r (max = pi*c/2 = 9.08).
print("max possible arc with circle through both anchors:", math.pi*c/2)
