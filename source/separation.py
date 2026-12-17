from lay import *
from checkspace import polygon,separate
def proj(n,p):
 v,t=mesh(n)
 shapes=v[t,:2].astype(np.float64)+p
 return shapes,shapes.min(1),shapes.max(1)
def detailed(a,b,limit=6.0):
 # For any triangle pair whose bounding boxes are less than limit apart, find an edge
 # normal that gives a separating slab of at least limit. Otherwise check all closest
 # vertex-to-segment distances. Projected separation is a lower bound on 3D clearance.
 tris,lo,hi=a
 B,bl,bh=b
 count=0
 best=1e6
 for tri,l,h in zip(tris,lo,hi):
  use=(bh[:,0]+limit>=l[0])&(bh[:,1]+limit>=l[1])&(bl[:,0]-limit<=h[0])&(bl[:,1]-limit<=h[1])
  if not use.any():continue
  U=B[use]
  for C in U:
   X=tri
   E=np.vstack([q-np.roll(q,1,0) for q in (X,C)])
   length=np.linalg.norm(E,axis=1);mask=length>1e-12
   axes=(E[mask,::-1]*[1,-1])/length[mask,None]
   A1=X@axes.T;A2=C@axes.T
   sep=max((A1.min(0)-A2.max(0)).max(),(A2.min(0)-A1.max(0)).max())
   if sep>=limit:continue
   assert sep>0
   count+=1
   for q,v in ((X,C),(C,X)):
    ve=np.roll(v,-1,0)-v
    delta=q[:,None,:]-v
    d=np.sum(delta*ve,-1)/np.maximum(np.sum(ve*ve,-1),1e-25)
    d=np.linalg.norm(delta-np.clip(d,0,1)[:,:,None]*ve,axis=2).min()
    best=min(best,d)
    assert d>limit,(d,limit)
 return count,best
def run(I,P):
 hulls=[polygon(files[i],p) for i,p in zip(I,P)]
 for ii,i in enumerate(I):
  for jj in range(ii):
   j=I[jj];a,b=hulls[ii],hulls[jj];lo=max(separate(a,b),separate(b,a))
   if lo<5.0:
    count,best=detailed(proj(files[i],P[ii]),proj(files[j],P[jj]),5.)
    print('projected triangles checked',i+1,j+1,'OK',flush=True)
 print(len(I),'parts',len(I)*(len(I)-1)//2,'pairs. XY margin >= 5 mm.',flush=True)
run(list(range(13)),coords)
run([1,2]+list(range(7,13)),[(97,200),(248,200)]+[(43+26*i,82) for i in range(4)]+[(199,82),(264,82)])
