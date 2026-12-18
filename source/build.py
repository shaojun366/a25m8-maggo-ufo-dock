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

# A sub-plate shares all coordinates with the verified 15-part layout.
def subset(tag,idx):
 build('A25M8_V6.2_'+tag,idx,[coords[i] for i in idx])

def aux(tag,entries):
 idx=[];points=[]
 for name,src,x,y in entries:
  if name not in names:
   names.append(name)
   files.append(src)
  i=names.index(name)
  assert files[i]==src
  idx.append(i)
  points.append((x,y))
  v=mesh(src)[0][:,:2]+[x,y]
  assert v.min()>6 and v[:,0].max()<319 and v[:,1].max()<314
  for j,pt in zip(idx[:-1],points[:-1]):
   u=mesh(files[j])[0][:,:2]+pt
   assert np.any((v.min(0)-u.max(0))>5) or np.any((u.min(0)-v.max(0))>5)
 build(tag,idx,points)

if __name__=='__main__':
 # A first 4-piece plate uses the actual dock panel for all three interfaces.
 first=[('Gauge_M','09_TestHook_M',120,160),('Rack','10_TestSlot',152,160),
        ('Key','11_Pawl',188,140),('Knob_M','05_Rear_M',188,176)]
 aux('A25M8_V6.2_00_Fit_M',first)
 aux('00_RT',[('Gauge_R','09_TestHook_R',112,160),('Gauge_T','09_TestHook_T',145,160),
              ('Knob_R','05_Rear_R',184,160),('Knob_T','05_Rear_T',221,160)])
 aux('00_Rail',[('Deck_sample','06_TestRail',146,160)])
 aux('00A_Phone_Test',[('Test_Phone','07_Phone',120,160),('Phone','04_Phone',205,160)])
 aux('00B_USB_Watch_Test',[('Test_Watch','07_Watch',120,203),('Watch','04_Watch',205,203),
                           ('Test_USB','07_USB',120,121),('USB','04_USB',205,121)])
 subset('09_Upgrade_Phone',[1,2,3,7,8,9,10,13,14])
 subset('11_Upgrade_All',[1,2,3]+list(range(7,15)))
 subset('15_All',list(range(15)))
 subset('13_Phone',list(range(11))+[13,14])
 subset('12_Earbuds',[0,1,2]+list(range(4,13)))
 subset('08_Upgrade_Earbuds',[1,2]+list(range(7,13)))
