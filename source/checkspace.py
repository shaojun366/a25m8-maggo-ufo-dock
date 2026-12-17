from lay import *
from scipy.spatial import ConvexHull
from itertools import combinations
def polygon(n,p):
 v=mesh(n)[0][:,:2]+np.array(p)
 return v[ConvexHull(v).vertices]
def separate(a,b):
 edge=np.roll(a,1,0)-a
 perpendicular=edge[:,::-1]*[1,-1]
 axes=perpendicular/np.linalg.norm(perpendicular,axis=1)[:,None]
 return np.max((b@axes.T).min(0)-(a@axes.T).max(0))
def spacing(files,coords):
 hulls=[polygon(*v) for v in zip(files,coords)]
 gaps=[]
 for (i,a),(j,b) in combinations(enumerate(hulls),2):
  d=max(separate(a,b),separate(b,a));gaps.append((round(d,3),i+1,j+1))
 print(sorted(gaps)[:13])
if __name__=='__main__':spacing(files,coords)
