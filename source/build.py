from lay import *
from collections import Counter
import hashlib
out=HERE/'out';out.mkdir(exist_ok=True)
def build(n,idx,points):
 d=w.CreateModel()
 # each copy is a complete independent mesh in the build, even when its geometry is identical
 for i,(x,y) in zip(idx,points):
  v,t=mesh(files[i]);o=d.AddMeshObject();o.SetName(names[i])
  o.SetGeometry([m.Position(tuple(p)) for p in v.tolist()],[m.Triangle(tuple(p)) for p in t.tolist()])
  assert o.IsValid() and o.IsManifoldAndOriented()
  d.AddBuildItem(o,w.GetTranslationTransform(x,y,0))
 f=out/(n+'.3mf')
 d.QueryWriter('3mf').WriteToFile(str(f))
 check(f,idx,points)
def check(f,idx,points):
 h=w.CreateModel();r=h.QueryReader('3mf');r.SetStrictModeActive(True);r.ReadFromFile(str(f))
 it=h.GetMeshObjects();models={};vertices={}
 while it.MoveNext():
  o=it.GetCurrentMeshObject();s=o.GetName();v,t=mesh(files[names.index(s)])
  assert o.GetTriangleCount()==len(t) and o.GetVertexCount()==len(v)
  assert o.IsValid() and o.IsManifoldAndOriented()
  assert o.GetResourceID() not in models
  models[o.GetResourceID()]=s
  pv=np.array([u.Coordinates[:] for u in o.GetVertices()],dtype='f')
  tri=np.array([u.Indices[:] for u in o.GetTriangleIndices()],dtype=int)
  assert np.allclose(pv,v,atol=1e-5,rtol=1e-6) and np.array_equal(tri,t)
  vertices[s]=pv
 assert len(models)==len(idx)
 it=h.GetBuildItems();used=[];allv=[]
 while it.MoveNext():
  b=it.GetCurrent();s=models[b.GetObjectResourceID()];mat=np.array(b.GetObjectTransform().Fields)
  i=idx[len(used)];xy=points[len(used)]
  assert names[i]==s and np.allclose(mat[:3],np.eye(3)) and np.allclose(mat[3],[*xy,0])
  used.append(s)
  pv=vertices[s]+mat[3]
  assert abs(pv[:,2].min())<1.e-5
  allv.append(pv)
 assert len(used)==len(set(used))==len(idx)
 u=np.vstack(allv);print(f.name,len(used),'independent objects, loaded and compared to original STL. Bounds',u.min(0).round(2),u.max(0).round(2),flush=True)
if __name__=='__main__':
 build('A25M8_V6.1_05_Watch',[4],[(162.5,160)])
 build('A25M8_V6.1_13_All',list(range(13)),coords)
 build('A25M8_V6.1_11_Phone',list(range(11)),coords[:11])
 build('A25M8_V6.1_12_Earbuds',[0,1,2]+list(range(4,13)),coords[:3]+coords[4:])
 build('A25M8_V6.1_08_Spares',[1,2]+list(range(7,13)),[(97,200),(248,200)]+[(43+26*i,82) for i in range(4)]+[(199,82),(264,82)])
