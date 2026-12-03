import numpy as np
# Verify correct Kabsch: given P = Q @ R + t (predicted is rotated ref), find rot s.t. P @ rot ≈ Q
np.random.seed(0)
Q=np.random.rand(50,3)
th=0.7; Rtrue=np.array([[np.cos(th),-np.sin(th),0],[np.sin(th),np.cos(th),0],[0,0,1.]])
t=np.array([2,3,1]); P=Q@Rtrue.T+t
P0,Q0=P-P.mean(0),Q-Q.mean(0)
H=P0.T@Q0; U,S,Vt=np.linalg.svd(H); d=np.sign(np.linalg.det(Vt.T@U.T))
for name,rot in [('U@Vt',U@np.diag([1,1,d])@Vt),('Vt.T@U.T',Vt.T@np.diag([1,1,d])@U.T)]:
    print(name, np.sqrt(np.mean(np.sum((P0@rot-Q0)**2,axis=1))))
