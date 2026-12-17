from pathlib import Path
import numpy as np,lib3mf as m,os,json,sys
ROOT=Path(__file__).resolve().parents[1]; os.chdir(ROOT)
w=m.get_wrapper()
def mesh(f):
 p=np.fromfile(f,dtype=[('n','<3f4'),('p','<9f4'),('end','<u2')],offset=84)['p'].reshape(-1,3)
 p[np.abs(p)<1.e-6]=0
 v,t=np.unique(p,axis=0,return_inverse=True)
 t=t.reshape(-1,3)
 return v,t
def audit(f):
 v,t=mesh(f)
 original=t.shape[0]
 t=t[np.all(np.roll(t,1,axis=1)!=t,axis=1)]
 edges=np.vstack([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]])
 u,c=np.unique(np.sort(edges,axis=1),axis=0,return_counts=True)
 print(f.stem, v.shape[0], len(t), np.sum(c!=2),original-len(t), np.round(np.ptp(v,axis=0),2),flush=True)
 if np.sum(c!=2)>0:print(v[u[c!=2][:2]])
if __name__=='__main__':
 for f in sorted(Path('parts').glob('*.stl')):audit(f)
