from check import *
def dummy(x,h,r):
 pts=[(0,5.4),(r*.44,5.4)]+[(.44*r+.56*r*sin(i*pi/32),5.4+(h-1.2)*(1-cos(i*pi/32))) for i in range(1,17)]+[(r,5.4+h-.7),(r-.42,5.4+h-.35),(0,5.4+h-.35)]
 a=cq.Workplane('XZ').polyline(pts).close().revolve(360,(0,0),(0,1))
 return shift(a,x)
def fake():
 a={}
 for i,(x,h,r) in enumerate([(wc,11.4,18.25),(0,12,30),(pc,12,30)]):
  a['Disk%d'%i]=dummy(x,h,r)
  a['Top%d'%i]=cyl(x,0,5.4+h-.35,r-.62,.35)
 a['Button']=cyl(wc,0,16.8,13,.62)
 for s,x in [(-1,wc),(1,pc)]:a['Band'+str(s)]=box(x*.5,0,6.95,abs(x)-30,24.8,3.3,.75)
 # plug + strain relief
 a['Plug']=box(0,-39.75,7.7,12,21.5,7.1,1.3)
 return a
def scene():
 B=fake()
 for tag,key in [("TestHook","09_TestHook"),("TestRail","06_TestRail")]:cq.exporters.export(get(key),"render/"+tag+".stl")
 for s,k in enumerate(names):
  a=shift(get('04_'+k),xs[s])
  cq.exporters.export(a,'render/Cap'+k+'.stl',tolerance=.025,angularTolerance=.12)
 for s,lr in [(-1,'L'),(1,'R')]:
  cq.exporters.export(shift(get('08_Buds'),s*sx),'render/Bud'+lr+'.stl')
 print('rings ready',flush=True)
 D=place()
 A=cq.Assembly(name='A25M8 V6.1')
 for tag,obj in D.items():
  c={'Deck':'#f55b36','Leg':'#254458','Cap':'#ffc045','Screw':'#ffc045','Slide':'#ffc045'}
  col=next(v for k,v in c.items() if k in tag)
  col=[int(col[i:i+2],16)/255 for i in [1,3,5]]
  A.add(world(obj),name=tag,color=cq.Color(*col))
  if not tag.startswith('Cap'):cq.exporters.export(obj,'render/'+tag+'.stl',tolerance=.032,angularTolerance=.14)
 for tag,obj in B.items():
  cq.exporters.export(obj,'render/'+tag+'.stl',tolerance=.04,angularTolerance=.16)
 A.export('assets/V6.1_preview_assembly.step')
 print('step ready',flush=True)
 for u in ['LegL','LegR','Slide','CapPhone','CapUSB','CapWatch']:test(D[u],D['Deck'],u+' vs deck')
 for k in ['Disk0','Disk1','Disk2','Plug','Band1','Band-1']:test(B[k],D['Deck'],k+' sample vs deck')
 for s,k in [(-1,'L'),(1,'R')]:
  a=shift(get('08_Buds'),s*sx)
  test(a,D['Deck'],'optional earbud ledge vs deck')
  test(a,D['CapUSB'],'earbuds vs cap')
  test(a,D['Screw'+k+'A'],'earbuds vs bolt')
  test(D['Screw'+k+'F'],D['Leg'+k],'foot vs screw')
  test(D['Screw'+k+'A'],D['Slide'],'slide vs screw')
 for n,x,dx in [('K60',0,40),('16PM',81.5,47)]:
  ca=box(x+14.5,56.25,13.37,dx,49,4.8,9.9)
  test(ca,D['Deck'],'camera '+n)
  for k in ['CapPhone','CapUSB','LegL','LegR']:
   test(ca,D[k],n+' '+k)
 for d in [56.5,80,90]:
  m=shift(get('03_Lift'),0,-d)
  test(m,B['Plug'],'plug '+str(d))
  test(m,D['Deck'],'deck vs slide '+str(d))
  test(m,box(0,83-d,18.17,80,166,13.0,10),'center phone '+str(d))
  print('clearance over desk',d,round(world(m).val().BoundingBox().zmin,3))
if __name__=='__main__':scene()
