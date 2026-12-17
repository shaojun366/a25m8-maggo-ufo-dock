from mesh import *
from functools import lru_cache
@lru_cache(None)
def get(n):return mesh(Path('parts')/(n+'.stl'))
def build(out,layout):
 d=w.CreateModel()
 regions=[]; obj={}
 for part,x,y in layout:
  v,t=get(part)
  b=v.min(axis=0);e=v.max(axis=0)
  assert abs(b[2])<.001
  rr=(round(float(x+b[0]),2),round(float(y+b[1]),2),round(float(x+e[0]),2),round(float(y+e[1]),2))
  assert rr[0]>6 and rr[1]>6 and rr[2]<344 and rr[3]<314,(part,rr)
  for tag,(x0,y0,x1,y1) in regions:
   assert rr[2]+3<=x0 or rr[3]+3<=y0 or x1+3<=rr[0] or y1+3<=rr[1],(part,rr,tag,(x0,y0,x1,y1))
  regions.append((part,rr))
  if part not in obj:
   o=d.AddMeshObject();o.SetName('V6.1_'+part)
   o.SetGeometry([m.Position(tuple(i)) for i in v.tolist()],[m.Triangle(tuple(i)) for i in t.tolist()])
   assert o.IsManifoldAndOriented() and o.IsValid(),part
   obj[part]=o
  d.AddBuildItem(obj[part],w.GetTranslationTransform(x,y,0))
 f='builds/'+out+'.3mf';d.QueryWriter('3mf').WriteToFile(f)
 g=w.CreateModel();r=g.QueryReader('3mf');r.SetStrictModeActive(True);r.ReadFromFile(f)
 assert len(layout)==g.GetBuildItems().Count()
 print(out,len(layout),'OK',round(min(x[1][0] for x in regions),1),round(min(x[1][1] for x in regions),1),round(max(x[1][2] for x in regions),1),round(max(x[1][3] for x in regions),1),flush=True)
def standard():
 build('00_Fit',[('06_TestRail',127,160),('09_TestHook',160,160)]+[('05_Rear_'+k,194,132+28*i) for i,k in enumerate('SML')]+[('10_TestSlot',220,160)])
 build('00A_Phone_Test',[('07_Phone',132,160),('04_Phone',217,160)])
 build('00B_USB_Watch_Test',[('07_Watch',132,203),('04_Watch',215,203),('07_USB',132,121),('04_USB',215,121)])
 build('01_Deck',[('01_Deck',175,160)])
 build('02_Feet_Lift',[('02_Foot',104,124),('02_Foot',246,124),('03_Lift',175,255)])
 for k in 'MSL':
  build('03_Rear_'+k,[('05_Rear_'+k,133+28*i,160) for i in range(4)])
 for variant in ["04"]:
  build(variant+'_Rings',[(variant+'_'+k,x,160) for x,k in zip([100,172,252],['Watch','USB','Phone'])])
 build('08_Optional_Earbuds',[('08_Buds',144,160),('08_Buds',206,160)])
if __name__=='__main__':standard()
