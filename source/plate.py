from lay import *
import struct
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
dt=np.dtype([('norm','<f4',3),('tri','<f4',(3,3)),('end','<u2')])
def read(b):
 assert len(b)==84+50*struct.unpack('<I',b[80:84])[0]
 return np.frombuffer(b,dtype=dt,offset=84)
whole=[]
def write(t,header):
 return header.encode('ascii').ljust(80,b' ')+struct.pack('<I',len(t))+t.tobytes()
out=HERE/'out'
for i,(src,nm,pt) in enumerate(zip(files,names,coords)):
 f=read((HERE/'parts'/(src+'.stl')).read_bytes()).copy()
 f['tri'][np.abs(f['tri'])<1e-6]=0
 f['tri']+=np.array([*pt,0],dtype=np.float32)
 whole.append(f)
 (out/(nm+'.stl')).write_bytes(write(f,('Anker A25M8 V6.1  |  ' if i==4 else 'Anker A25M8 V6  |  ' if i in (0,5,6) else 'Anker A25M8 V6.2  |  ')+nm+'  |  mm'))
model=np.concatenate(whole)
s=out/'A25M8_V6.2_15_All.stl'
s.write_bytes(write(model,'A25M8 V6.2 | 15 parts including two rack keys | mm'))
p=read(s.read_bytes())['tri']
v,ids=np.unique(p.reshape(-1,3),axis=0,return_inverse=True)
t=ids.reshape(-1,3)
g=coo_matrix((np.ones(t.size,dtype=np.uint8),(t.ravel(),np.roll(t,1,axis=1).ravel())),shape=(len(v),len(v)))
n,cc=connected_components(g,directed=False)
print('STL parts, faces',n,len(p),flush=True)
e=g.tocsr()
print('unique edges',e.nnz,'orientation errors',(e-e.T).nnz,'peak incidence',e.data.max())
assert n==15 and e.data.max()==1 and (e-e.T).nnz==0
assert np.all(np.ptp(p,axis=1).max(axis=1)>0)
for nm,a in zip(names,whole):
 x=read((out/(nm+'.stl')).read_bytes())
 assert np.array_equal(x,a)
 print(nm,len(x),'triangles',flush=True)
