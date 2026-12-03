import numpy as np
# sanity: P points = R points rotated+translated; check both rotation conventions
R=np.array([[0,1.,0],[1,0,0],[0,0,1.]])  # a reflection-free swap? det=-1 actually
# use proper rotation: 90 deg about z
th=np.pi/2
Rtrue=np.array([[np.cos(th),-np.sin(th),0],[np.sin(th),np.cos(th),0],[0,0,1.]])
P=np.random.rand(50,3)@Rtrue.T+np.array([5,3,2])
Q=np.random.rand(50,3)  # reference
def kabsch(P,Q,convention):
    Pc,Qc=P.mean(0),Q.mean(0); P0,Q0=P-Pc,Q-Qc
    H=P0.T@Q0; U,S,Vt=np.linalg.svd(H); d=np.sign(np.linalg.det(Vt.T@U.T))
    if convention=='U_Vt': rot=U@np.diag([1,1,d])@Vt
    else: rot=Vt.T@np.diag([1,1,d])@U.T
    return np.sqrt(np.mean(np.sum((P0@rot-Q0)**2,axis=1)))
print('U@Vt rmsd',kabsch(P,Q,'U_Vt'),'| V@U.T rmsd',kabsch(P,Q,'V_Ut'))
