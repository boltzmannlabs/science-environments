import numpy as np
th=np.pi/2
Rtrue=np.array([[np.cos(th),-np.sin(th),0],[np.sin(th),np.cos(th),0],[0,0,1.]])
P=np.random.rand(50,3)@Rtrue.T+np.array([5,3,2])
Q=np.random.rand(50,3)
P0,Q0=P-P.mean(0),Q-Q.mean(0)
H=P0.T@Q0; U,S,Vt=np.linalg.svd(H)
d=np.sign(np.linalg.det(Vt.T@U.T))
for name,rot in [('U@Vt',U@np.diag([1,1,d])@Vt),('Vt.T@U.T',Vt.T@np.diag([1,1,d])@U.T)]:
    # RMSD after applying rot to P0
    print(name,'P@rot vs Q',np.sqrt(np.mean(np.sum((P0@rot-Q0)**2,axis=1))),
          '| P@rot.T vs Q',np.sqrt(np.mean(np.sum((P0@rot.T-Q0)**2,axis=1))))
# expected: rot should map P onto Q; Rtrue.T maps P back
print('true inverse',np.sqrt(np.mean(np.sum((P0@Rtrue.T-Q0)**2,axis=1)))) if False else None
