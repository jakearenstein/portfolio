import numpy as np
names=list('ABCDEF')
xy=np.array([[0,0],[12,0],[4,3],[4,0],[8,3],[8,0]])*1000.
mem=['AC','BE','CE','AD','DF','BF','CD','EF','CF']
def analyze(od):
 od=np.array(od); di=od-4
 A=np.pi/4*(od**2-di**2); I=np.pi/64*(od**4-di**4); E=200000
 L=[]; B=np.zeros((9,12)); w=np.zeros(12)
 for j,m in enumerate(mem):
  a,b=map(names.index,m); v=xy[b]-xy[a]; l=np.linalg.norm(v); L.append(l)
  B[j,2*a:2*a+2]=-v/l; B[j,2*b:2*b+2]=v/l
  w[[2*a+1,2*b+1]]-=7850*A[j]*l*1e-9*9.81/2
 L=np.array(L); mass=7850*A*L*1e-9; K=B.T@np.diag(E*A/L)@B
 free=np.array([i for i in range(12) if i not in [0,1,3]])
 load=np.zeros(12); load[[1,3,7,11]]=[-2500,-2500,-5000,-5000]
 def solve(f):
  u=np.zeros(12); u[free]=np.linalg.solve(K[np.ix_(free,free)],f[free])
  return u,E*A/L*(B@u),K@u-f
 u,N,R=solve(load+w); u0,N0,R0=solve(load); virtual=[]
 for node in 'CDEF':
  f=np.zeros(12); f[2*names.index(node)+1]=-1; virtual.append(solve(f)[1])
 V=np.array(virtual).T; delta=(N*L/(A*E))@V
 fy=345*A/np.where(abs(N)>1e-7,abs(N),np.nan)
 fb=np.pi**2*E*I/L**2/np.where(N< -1e-7,-N,np.nan)
 assert np.allclose(delta,-u[[5,7,9,11]])
 print('mass kg',mass.sum()*2,'N',N,'virtual',V,'delta mm',delta,'live-only mm',-u0[1::2],'reactions N',R,'yield FS',fy,'buckling FS',fb)
analyze([70,70,55,25,25,25,20,20,40])
analyze([70,70,55,15,15,15,12,12,40])
